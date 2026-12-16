"""Validate the official gateway base in the reviewed Dockerfile and release policy."""

import argparse
import json
from pathlib import Path
import re

import yaml


RUNTIME_REPOSITORY = "cgr.dev/chainguard/wolfi-base"
DOCKERFILE = "./deploy/apisix-runtime/Dockerfile"
CONTEXT = "./deploy/apisix-runtime"
REPOSITORY = "ghcr.io/smartappli/archideal-apisix"
VERSION_PREFIX = "https://github.com/apache/apisix/releases/tag/"


def validate_base(image: dict, source_root: Path) -> tuple[str, str]:
    if (image.get("repository"), image.get("kind"), image.get("context"), image.get("dockerfile")) != (
        REPOSITORY, "first-party", CONTEXT, DOCKERFILE,
    ):
        raise ValueError("APISIX must use the reviewed first-party build and repository.")
    base = image.get("upstreamBase")
    if not isinstance(base, dict) or set(base) != {"reference", "sourceRelease"}:
        raise ValueError("APISIX requires an immutable official base and release.")
    reference, release = base["reference"], base["sourceRelease"]
    if not isinstance(reference, str) or not re.fullmatch(r"apache/apisix@sha256:[0-9a-f]{64}", reference):
        raise ValueError("APISIX base must be an immutable apache/apisix image.")
    digest = reference.split("@")[1]
    if digest == "sha256:" + "0" * 64:
        raise ValueError("APISIX base has a placeholder digest.")
    version = release.removeprefix(VERSION_PREFIX) if isinstance(release, str) else ""
    if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", version) or release != VERSION_PREFIX + version:
        raise ValueError("APISIX requires an official stable source release.")
    if tuple(map(int, version.split("."))) < (3, 21, 0):
        raise ValueError("APISIX base is below the reviewed minimum version.")
    runtime = image.get("runtimeBase")
    if (
        not isinstance(runtime, str)
        or not re.fullmatch(re.escape(RUNTIME_REPOSITORY) + r"@sha256:[0-9a-f]{64}", runtime)
        or runtime.endswith("0" * 64)
    ):
        raise ValueError("APISIX requires an immutable Wolfi runtime base.")
    module = image.get("samlSource")
    if (
        not isinstance(module, dict)
        or set(module) != {"url", "sha256"}
        or module["url"] != "https://codeload.github.com/api7/lua-resty-saml/tar.gz/refs/tags/v0.2.7"
        or not re.fullmatch(r"[0-9a-f]{64}", str(module["sha256"]))
        or module["sha256"] == "0" * 64
    ):
        raise ValueError("Invalid APISIX SAML source or archive digest.")
    expected = [
        f"FROM apache/apisix:{version}-ubuntu@{digest} AS upstream",
        f"FROM {runtime} AS saml",
        f"FROM {runtime}",
    ]
    instructions = (source_root / DOCKERFILE).read_text(encoding="utf-8").splitlines()
    if [line.strip() for line in instructions if re.match(r"^\s*FROM\s", line, re.I)] != expected:
        raise ValueError("APISIX Dockerfile FROM must match the reviewed upstream tag and digest.")
    archive = f"ADD --checksum=sha256:{module['sha256']} {module['url']} /tmp/saml.tar.gz"
    if [line.strip() for line in instructions if re.match(r"^\s*ADD\s", line, re.I)] != [archive]:
        raise ValueError("APISIX SAML source must match the reviewed archive.")
    return version, digest.removeprefix("sha256:")


def dependencies(image: dict) -> list[dict]:
    base = image["upstreamBase"]
    version = base["sourceRelease"].removeprefix(VERSION_PREFIX)
    return [
        {
            "uri": f"pkg:docker/apache/apisix@{version}-ubuntu",
            "digest": {"sha256": base["reference"].split("@sha256:")[1]},
        },
        {
            "uri": f"pkg:docker/{RUNTIME_REPOSITORY}",
            "digest": {"sha256": image["runtimeBase"].split("@sha256:")[1]},
        },
        {
            "uri": image["samlSource"]["url"],
            "digest": {"sha256": image["samlSource"]["sha256"]},
        },
    ]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--github-output", type=Path, required=True)
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[2]
    policy = yaml.safe_load((root / "deploy/kubernetes/supply-chain-policy.yaml").read_text(encoding="utf-8"))
    image = policy["images"]["IMAGE_APISIX"]
    version, _ = validate_base(image, root)
    with args.github_output.open("a", encoding="utf-8") as output:
        print(f"version={version}", file=output)
        print(f"dependencies={json.dumps(dependencies(image))}", file=output)
        print(f"image={image['upstreamBase']['reference']}", file=output)


if __name__ == "__main__":
    main()
