"""Verify the official inputs used to rebuild OAuth2 Proxy and describe their provenance."""

import argparse
from dataclasses import dataclass
import json
from pathlib import Path
import re


SOURCE = "https://github.com/oauth2-proxy/oauth2-proxy"
UPSTREAM_IMAGE = "quay.io/oauth2-proxy/oauth2-proxy"
CONTEXT = "./deploy/oauth2-proxy"
DOCKERFILE = CONTEXT + "/Dockerfile"
REPOSITORY = "ghcr.io/smartappli/archideal-oauth2-proxy"


@dataclass(frozen=True)
class Inputs:
    tag: str
    image: str
    commit: str
    archive_sha256: str
    go_version: str
    builder_tag: str
    builder_sha256: str

    @property
    def release(self) -> str:
        return f"{SOURCE}/releases/tag/{self.tag}"

    def dependencies(self) -> list[dict]:
        return [
            {
                "uri": f"pkg:docker/{UPSTREAM_IMAGE}@{self.tag}",
                "digest": {"sha256": self.image.split("@sha256:")[1]},
            },
            {
                "uri": f"git+{SOURCE}@refs/tags/{self.tag}",
                "digest": {"gitCommit": self.commit},
            },
            {
                "uri": f"https://codeload.github.com/oauth2-proxy/oauth2-proxy/tar.gz/{self.commit}",
                "digest": {"sha256": self.archive_sha256},
            },
            {
                "uri": f"pkg:docker/golang@{self.builder_tag}",
                "digest": {"sha256": self.builder_sha256},
            },
        ]


def read_inputs(root: Path) -> Inputs:
    pins = json.loads(
        (root / "deploy/kubernetes/upstream-images.json").read_text(encoding="utf-8")
    )
    entries = pins.get("images") if isinstance(pins, dict) else None
    if (
        not isinstance(entries, list)
        or len(entries) != 1
        or not isinstance(entries[0], dict)
    ):
        raise ValueError("Expected the reviewed OAuth2 Proxy base pin.")
    pin = entries[0]
    release = pin.get("source_release")
    tag = (
        release.removeprefix(SOURCE + "/releases/tag/")
        if isinstance(release, str)
        else ""
    )
    version = re.fullmatch(r"v(\d+)\.(\d+)\.(\d+)", tag)
    if (
        pin.get("values_key") != "IMAGE_OAUTH2_PROXY"
        or pin.get("source_repository") != SOURCE
        or pin.get("build_repository") != SOURCE
        or pin.get("expected_repository") != UPSTREAM_IMAGE
        or not version
        or tuple(map(int, version.groups())) < (7, 15, 6)
        or release != SOURCE + "/releases/tag/" + tag
        or not isinstance(pin.get("image"), str)
        or not re.fullmatch(
            re.escape(UPSTREAM_IMAGE) + r"@sha256:(?!0{64}$)[0-9a-f]{64}", pin["image"]
        )
    ):
        raise ValueError(
            "OAuth2 Proxy requires the reviewed official release and immutable base."
        )
    lines = (root / DOCKERFILE).read_text(encoding="utf-8").splitlines()
    stages = [line.strip() for line in lines if re.match(r"^\s*FROM\s", line, re.I)]
    source = [line.strip() for line in lines if re.match(r"^\s*ADD\s", line, re.I)]
    if (
        len(stages) != 2
        or stages[1] != f"FROM {UPSTREAM_IMAGE}:{tag}@{pin['image'].split('@')[1]}"
    ):
        raise ValueError(
            "OAuth2 Proxy final stage must use its reviewed official base."
        )
    builder = re.fullmatch(
        r"FROM golang:((\d+\.\d+\.\d+)-trixie)@sha256:([0-9a-f]{64}) AS build",
        stages[0],
    )
    archive = (
        re.fullmatch(
            r"ADD --checksum=sha256:([0-9a-f]{64}) https://codeload\.github\.com/"
            r"oauth2-proxy/oauth2-proxy/tar\.gz/([0-9a-f]{40}) /tmp/source\.tar\.gz",
            source[0],
        )
        if len(source) == 1
        else None
    )
    if (
        not builder
        or not archive
        or builder[3] == "0" * 64
        or archive[1] == "0" * 64
        or archive[2] == "0" * 40
        or tuple(map(int, builder[2].split("."))) < (1, 27, 5)
    ):
        raise ValueError(
            "OAuth2 Proxy requires the pinned Go builder and checksummed source commit."
        )
    return Inputs(
        tag, pin["image"], archive[2], archive[1], builder[2], builder[1], builder[3]
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--github-output", type=Path, required=True)
    args = parser.parse_args()
    inputs = read_inputs(Path(__file__).resolve().parents[2])
    with args.github_output.open("a", encoding="utf-8") as output:
        for key, value in {
            "image": inputs.image,
            "tag": inputs.tag,
            "release": inputs.release,
            "commit": inputs.commit,
            "go_version": inputs.go_version,
            "dependencies": json.dumps(inputs.dependencies(), separators=(",", ":")),
        }.items():
            print(f"{key}={value}", file=output)
