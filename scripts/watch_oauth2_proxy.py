"""Maintain one review issue for new official OAuth2 Proxy releases."""

import json
import os
import re
import subprocess
from pathlib import Path

PINS = Path(__file__).resolve().parents[1] / "deploy/kubernetes/upstream-images.json"
UPSTREAM = "oauth2-proxy/oauth2-proxy"
RELEASE = f"https://github.com/{UPSTREAM}/releases/tag/"
MARKER = "<!-- archideal:official-oauth2-proxy -->"


def version(tag):
    if not re.fullmatch(r"v[0-9]+\.[0-9]+\.[0-9]+", tag):
        raise ValueError(f"Expected a stable OAuth2 Proxy release tag, got {tag!r}")
    return tuple(map(int, tag[1:].split(".")))


def reconcile(pin, release, tickets, endpoint):
    latest = release["tag_name"]
    if release["draft"] or release["prerelease"] or release["html_url"] != RELEASE + latest:
        raise ValueError("Expected a published stable release from the official repository")
    current = pin["source_release"].removeprefix(RELEASE)
    ticket = next(
        (
            item
            for item in tickets
            if "pull_request" not in item and (item.get("body") or "").startswith(MARKER)
        ),
        None,
    )
    if version(latest) <= version(current):
        if ticket and ticket["state"] == "open":
            return "PATCH", f"{endpoint}/{ticket['number']}", {"state": "closed"}
        return None

    title = f"Review official OAuth2 Proxy {latest}"
    if ticket and ticket["title"] == title:
        return None  # Respect a maintainer's decision to close this version's review.
    body = (
        f"{MARKER}\nThe official publisher released [{latest}]({RELEASE}{latest}). "
        f"ArchiDEAL currently pins {current} at `{pin['image']}`.\n\n"
        f"Review the release notes and resolve `quay.io/{UPSTREAM}:{latest}` to its digest. "
        "Open a pull request updating both `source_release` and `image` in "
        "`deploy/kubernetes/upstream-images.json`. Update the source commit, archive checksum, "
        "version and base in `deploy/oauth2-proxy/Dockerfile` and review the Go dependency patch. "
        "Check Trivy, the runtime flags and signed release evidence for the rebuilt digest."
    )
    fields = {"title": title, "body": body}
    if ticket:
        return "PATCH", f"{endpoint}/{ticket['number']}", {**fields, "state": "open"}
    return "POST", endpoint, fields


def main():
    pins = json.loads(PINS.read_text(encoding="utf-8"))["images"]
    pin = next(image for image in pins if image["values_key"] == "IMAGE_OAUTH2_PROXY")
    release = json.loads(
        subprocess.check_output(["gh", "api", f"repos/{UPSTREAM}/releases/latest"])
    )
    endpoint = f"repos/{os.environ['GITHUB_REPOSITORY']}/issues"
    # Query the issue API directly so newly opened tickets are visible without search indexing.
    pages = json.loads(
        subprocess.check_output(
            [
                "gh",
                "api",
                "--paginate",
                "--slurp",
                f"{endpoint}?state=all&creator=github-actions%5Bbot%5D&per_page=100",
            ]
        )
    )
    tickets = (ticket for page in pages for ticket in page)
    change = reconcile(pin, release, tickets, endpoint)
    if change:
        method, path, fields = change
        subprocess.run(
            ["gh", "api", "--method", method, path, "--input", "-", "--silent"],
            input=json.dumps(fields),
            text=True,
            check=True,
        )
    print(f"Reviewed pin: {pin['source_release']}. Latest official release: {release['tag_name']}.")


if __name__ == "__main__":
    main()
