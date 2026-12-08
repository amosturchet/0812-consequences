"""Render the catalogue and its dependency graph from one Markdown file per result."""

import json
import re
import sys
import tomllib
from graphlib import CycleError, TopologicalSorter
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
FIELDS = {"title", "depends", "reference", "url"}
SLUG = re.compile(r"[a-z][a-z0-9]*(?:-[a-z0-9]+)*")


def read_entries():
    entries = {}
    for path in sorted((ROOT / "results").glob("*.md")):
        result_id = path.stem
        if not SLUG.fullmatch(result_id):
            raise ValueError(f"{path.name}: use a lowercase hyphenated filename")

        source = path.read_text(encoding="utf-8")
        opening, _, remainder = source.partition("\n")
        header, closing, body = remainder.partition("\n+++\n")
        if opening != "+++" or not closing or not body.strip():
            raise ValueError(f"{path.name}: expected TOML between +++ lines and a statement")
        try:
            entry = tomllib.loads(header)
        except tomllib.TOMLDecodeError as error:
            raise ValueError(f"{path.name}: {error}") from error

        if entry.keys() != FIELDS:
            raise ValueError(f"{path.name}: expected {', '.join(sorted(FIELDS))}")
        for field in ("title", "reference", "url"):
            value = entry[field]
            if not isinstance(value, str) or not value.strip() or "\n" in value or "\r" in value:
                raise ValueError(f"{path.name}: {field} must be a nonempty single line")
        url = urlsplit(entry["url"])
        if url.scheme != "https" or not url.netloc or re.search(r'[\s<>]', entry["url"]):
            raise ValueError(f"{path.name}: use an HTTPS reference URL")
        dependencies = entry["depends"]
        if not isinstance(dependencies, list) or not all(isinstance(item, str) for item in dependencies):
            raise ValueError(f"{path.name}: depends must be a list of result IDs")
        if len(set(dependencies)) != len(dependencies):
            raise ValueError(f"{path.name}: remove duplicate dependencies")
        entries[result_id] = dict(entry, body=body.strip())

    if not entries:
        raise ValueError("No result entries found")
    for result_id, entry in entries.items():
        missing = set(entry["depends"]) - entries.keys()
        if missing:
            raise ValueError(f"{result_id}.md: unknown dependencies {', '.join(sorted(missing))}")
    return entries


def graph(entries, order):
    yield '::: {.dependency-graph tabindex="0" role="region" aria-label="Dependency diagram"}'
    yield ''
    yield '```{dot}'
    yield '//| fig-responsive: true'
    # Keep Graphviz's aspect ratio instead of Quarto's default figure size.
    yield '//| fig-width: null'
    yield '//| fig-height: null'
    yield 'digraph {'
    yield '  graph [rankdir=LR, bgcolor="transparent", nodesep=.22, ranksep=.38];'
    yield '  node [shape=box, style="rounded,filled", fillcolor="#ffffff", color="#a8a3a0",'
    yield '        fontname="Helvetica", fontsize=12, fontcolor="#202428", margin=".13,.09"];'
    yield '  edge [color="#76716e", arrowsize=.65];'
    for result_id in order:
        entry = entries[result_id]
        node = json.dumps(result_id)
        title = json.dumps(entry["title"], ensure_ascii=False)
        accent = ', fillcolor="#f3eaea", color="#8a3b3b"' if not entry["depends"] else ""
        yield f'  {node} [label={title}, URL="#{result_id}"{accent}];'
        target = node
        if len(entry["depends"]) > 1:
            target = json.dumps(f"joint:{result_id}")
            yield f'  {target} [label="AND", shape=diamond, fontsize=9, margin=".03,.02"];'
            yield f'  {target} -> {node};'
        for dependency in entry["depends"]:
            yield f'  "{dependency}" -> {target};'
    yield '}'
    yield '```'
    yield ''
    yield ':::'


def markdown_text(value):
    return re.sub(r"([\\`*_{}\[\]<>$])", r"\\\1", value)


def catalogue(entries, order):
    yield '## Dependencies'
    yield ''
    guide = 'Follow an arrow from a hypothesis to a consequence. Select a result to read its statement.'
    if any(len(entry["depends"]) > 1 for entry in entries.values()):
        guide += ' An AND node means the incoming hypotheses are used together.'
    yield guide
    yield ''
    yield from graph(entries, order)
    yield ''
    yield '## Statements'
    for result_id in order:
        entry = entries[result_id]
        title = markdown_text(entry["title"])
        yield ''
        yield f'### {title} {{#{result_id}}}'
        yield ''
        yield '::: {.result-meta}'
        if entry["depends"]:
            links = ", ".join(
                f'[{markdown_text(entries[dependency]["title"])}](#{dependency})'
                for dependency in entry["depends"]
            )
            yield f'Assumes {links}'
        else:
            yield 'Announced hypothesis'
        yield ':::'
        yield ''
        yield entry["body"]
        yield ''
        yield f'[{markdown_text(entry["reference"])}](<{entry["url"]}>)'


def main():
    try:
        entries = read_entries()
        dependencies = {result_id: entry["depends"] for result_id, entry in entries.items()}
        order = list(TopologicalSorter(dependencies).static_order())
        output = "\n".join(catalogue(entries, order)) + "\n"
        (ROOT / "_catalog.qmd").write_text(output, encoding="utf-8")
    except CycleError as error:
        sys.exit(f"Dependency cycle: {' -> '.join(error.args[1])}")
    except ValueError as error:
        sys.exit(str(error))


if __name__ == "__main__":
    main()
