"""Build the four ChatGPT uploads and the single-file Project edition."""

from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


ROOT = Path(__file__).resolve().parents[1]
NAMES = ("ig-field-research", "ig-field-strategy", "ig-field-production", "ig-field-review")


def add_text(archive, name, content):
    entry = ZipInfo(name, date_time=(2026, 1, 1, 0, 0, 0))
    entry.compress_type = ZIP_DEFLATED
    entry.external_attr = 0o100644 << 16
    archive.writestr(entry, content)


def build():
    output = ROOT / "downloads"
    output.mkdir(exist_ok=True)
    licence = (ROOT / "LICENSE").read_bytes()
    sections = [
        "# Instagram content workflows for a ChatGPT Project",
        "Use the workflow matching the request. Each reference mentioned in a workflow appears under its filename in this document. Keep your brand brief in a separate private Project source.",
    ]
    for name in NAMES:
        source = ROOT / "skills" / name
        references = sorted((source / "references").glob("*.md"))
        documents = [source / "SKILL.md", *references]
        anchors = {ref: f"{name}-{ref.stem}" for ref in references}
        with ZipFile(output / f"{name}.zip", "w") as archive:
            for document in documents:
                if document.is_symlink() or not document.resolve().is_relative_to(source.resolve()):
                    raise ValueError(f"Expected a regular skill document: {document}")
                relative = document.relative_to(source).as_posix()
                data = document.read_bytes()
                add_text(archive, f"{name}/{relative}", data)
                body = data.decode().strip()
                if document in anchors:
                    sections.append(f'<a name="{anchors[document]}"></a>')
                else:
                    for ref, anchor in anchors.items():
                        target = ref.relative_to(source).as_posix()
                        body = body.replace(f"]({target})", f"](#{anchor})")
                sections.extend((f"## {name}/{relative}", body))
            add_text(archive, f"{name}/LICENSE.txt", licence)
    sections.extend(("## Licence and credits", licence.decode().strip()))
    (output / "instagram-project-guide.md").write_text("\n\n".join(sections) + "\n", encoding="utf-8")


if __name__ == "__main__":
    build()
