#!/usr/bin/env python3
"""Check the six editions, practice notebook and links without network access."""

import json
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
LANGUAGES = ("fr", "en", "de", "nl", "es", "pt")
SITE = "https://smartappli.github.io/IoARR/"
FENCE = re.compile(r"^```([^\n]*)\n(.*?)^```$", re.MULTILINE | re.DOTALL)
LINK = re.compile(r"\]\(([^)\s]+)\)")


def check(valid, reason):
    if not valid:
        raise ValueError(reason)


def read(path):
    return path.read_text(encoding="utf-8")


def check_links(path, source, labs):
    for target in LINK.findall(FENCE.sub("", source)):
        url = urlsplit(target)
        if url.scheme or not url.path:
            continue
        dest = (path.parent / unquote(url.path)).resolve()
        check(
            dest.is_relative_to(ROOT) and dest.exists(), f"{path}: broken link {target}"
        )
        if dest == DOCS / "index.html" and url.fragment:
            lang, lab = url.fragment.split("/")
            check(
                lang in LANGUAGES and lab in labs, f"{path}: unknown exercise {target}"
            )


def signature(path, source):
    blocks = FENCE.findall(source)
    check(source.count("```") == 2 * len(blocks), f"{path}: unbalanced fences")
    result = []
    for kind, body in blocks:
        if kind == "mermaid":
            check(
                body.startswith(("flowchart ", "sequenceDiagram")),
                f"{path}: bad diagram",
            )
            body = re.sub(r'"[^"\n]*"', '""', body)
            body = re.sub(r"( as |: ).*", r"\1", body)
        result.append((kind, body))
    return result


def check_readmes(labs):
    readmes = {
        lang: ROOT / ("README.md" if lang == "en" else f"README.{lang}.md")
        for lang in LANGUAGES
    }
    english = read(readmes["en"])
    blocks = signature(readmes["en"], english)
    badges = re.findall(r"^\[!\[.*$", english, re.MULTILINE)
    for lang, path in readmes.items():
        text = read(path)
        check_links(path, text, labs)
        check(signature(path, text) == blocks, f"{path}: different commands or diagram")
        check(
            re.findall(r"^\[!\[.*$", text, re.MULTILINE) == badges,
            f"{path}: different badges",
        )
        links = set(LINK.findall(text))
        for other, target in readmes.items():
            if other != lang:
                check(target.name in links, f"{path}: missing {other} README switch")
        for item in ("12-events", "13-rustfs", "14-stream", "15-render", "41-recovery"):
            check(f"docs/{lang}/{item}.md" in links, f"{path}: wrong {item} language")
        check(
            f"docs/index.html#{lang}/30-replay" in links,
            f"{path}: wrong offline lab language",
        )

    for path in (*readmes.values(), DOCS / "README.md"):
        links = set(LINK.findall(read(path)))
        check(SITE in links, f"{path}: missing GitHub Pages link")
        for lang in LANGUAGES:
            check(f"{SITE}{lang}/" in links, f"{path}: missing {lang} handbook link")
            check(
                f"{SITE}lab.html#{lang}/30-replay" in links,
                f"{path}: missing {lang} lab link",
            )


def main():
    data = (
        read(DOCS / "lab-data.js")
        .strip()
        .removeprefix("const practice = ")
        .removesuffix(";")
    )
    content = json.loads(data)
    labs = content["labs"]
    check(len(labs) == 6, "Expected six interactive exercises")
    check("30-replay" in labs, "Missing first exercise")
    check_readmes(labs)
    for key, texts in content["labels"].items():
        check(
            len(texts) == len(LANGUAGES) and all(texts),
            f"Missing UI translation for {key}",
        )
    for lang in LANGUAGES:
        check(
            f'value="{lang}"' in read(DOCS / "index.html"),
            f"Missing selector for {lang}",
        )
    for path in [*DOCS.glob("*.md"), *DOCS.glob("runbooks/*.md")]:
        check_links(path, read(path), labs)

    names = {path.name for path in (DOCS / "fr").glob("*.md")}
    check("README.md" in names and len(names) >= 25, "Incomplete handbook")
    alerts = set(
        re.findall(
            r"alert: IoARR(\w+)",
            read(ROOT / "deploy/kubernetes/base/observability.yaml"),
        )
    )
    check(alerts, "No alert definitions found")
    diagrams = 0
    for i, lang in enumerate(LANGUAGES):
        folder = DOCS / lang
        actual = {path.name for path in folder.glob("*.md")}
        check(actual == names, f"{lang}: different pages {actual ^ names}")
        index = read(folder / "README.md")
        for name in sorted(names):
            path = folder / name
            text = read(path)
            check(
                text.startswith("# ") and "\ufffd" not in text, f"{path}: invalid text"
            )
            if name != "README.md":
                check(f"]({name})" in index, f"{path}: missing from contents")
            for other in LANGUAGES:
                if lang != other:
                    check(
                        f"](../{other}/{name})" in text,
                        f"{path}: missing {other} switch",
                    )
            check_links(path, text, labs)
            actual_blocks = signature(path, text)
            ref = DOCS / "fr" / name
            check(
                actual_blocks == signature(ref, read(ref)),
                f"{path}: different commands or diagram",
            )
            diagrams += sum(kind == "mermaid" for kind, _ in actual_blocks)
        for key in alerts:
            check(
                f"`{key}`" in read(folder / "43-alerts.md"),
                f"{lang}: missing alert {key}",
            )
        for lab, item in labs.items():
            text = read(folder / (lab + ".md"))
            check(
                f"../index.html#{lang}/{lab}" in text, f"{lang}: wrong lab link {lab}"
            )
            for localized in item["params"]:
                check(
                    len(localized) == 6 and localized[i].replace("~", "`") in text,
                    f"{lang}: stale text {lab}",
                )
            for n, (example, answer) in enumerate(item["cases"]):
                check(
                    example in text and f"{chr(65 + n)} → {answer}" in text,
                    f"{lang}: wrong answer {lab}",
                )

    print(
        f"Checked {len(LANGUAGES)} project READMEs and {len(names) * len(LANGUAGES)} "
        f"handbook pages with {diagrams} diagrams and {len(labs)} labs."
    )


if __name__ == "__main__":
    main()
