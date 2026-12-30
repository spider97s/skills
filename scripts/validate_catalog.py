"""Validate the repository's skill format and local documentation references."""
from __future__ import annotations

import argparse
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml


NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")
INLINE_LINK = re.compile(r"\]\(\s*(?:<([^>\n]+)>|([^\s)]+))")
FENCE = re.compile(r"^\s{0,3}(`{3,}|~{3,})")


class StrictLoader(yaml.SafeLoader):
    """Reject duplicate mapping keys rather than silently overriding them."""

    def construct_mapping(self, node, deep=False):
        self.flatten_mapping(node)
        result = {}
        for key_node, value_node in node.value:
            key = self.construct_object(key_node, deep=deep)
            try:
                if key in result:
                    raise yaml.YAMLError(f"duplicate key: {key}")
                result[key] = self.construct_object(value_node, deep=deep)
            except TypeError as exc:
                raise yaml.YAMLError("unhashable mapping key") from exc
        return result


def parse_mapping(text: str) -> dict:
    value = yaml.load(text, Loader=StrictLoader)
    if not isinstance(value, dict):
        raise ValueError("expected a YAML mapping")
    return value


def read_frontmatter(path: Path) -> dict:
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0].strip() != "---":
        raise ValueError("missing opening frontmatter delimiter")
    try:
        end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    except StopIteration as exc:
        raise ValueError("missing closing frontmatter delimiter") from exc
    if not any(line.strip() for line in lines[end + 1 :]):
        raise ValueError("empty instruction body")
    return parse_mapping("\n".join(lines[1:end]))


def inline_destinations(text: str):
    """Find ordinary inline Markdown links outside fenced code.

    This checks path existence, not fragments, reference-style links,
    external URLs, or full Markdown syntax.
    """
    fence = None
    for line in text.splitlines():
        marker = FENCE.match(line)
        if marker:
            delimiter = marker.group(1)
            if fence is None:
                fence = delimiter
            elif delimiter[0] == fence[0] and len(delimiter) >= len(fence):
                fence = None
            continue
        if fence is not None:
            continue
        plain = re.sub(r"`+[^`]*`+", "", line)
        for match in INLINE_LINK.finditer(plain):
            yield match.group(1) or match.group(2)


def local_target(root: Path, source: Path, destination: str) -> Path | None:
    url = urlsplit(destination)
    if url.scheme or url.netloc or not url.path:
        return None
    path = unquote(url.path)
    target = (root / path.lstrip("/") if path.startswith("/") else source.parent / path).resolve()
    if not target.is_relative_to(root):
        raise ValueError(f"link escapes repository: {destination}")
    return target


def validate(root: Path) -> list[str]:
    root = root.resolve()
    errors: list[str] = []

    def add(path: Path, message: str):
        errors.append(f"{path.relative_to(root)}: {message}")

    skill_root = root / "skills"
    catalog = root / "README.md"
    if not skill_root.is_dir():
        return ["skills/: missing skill directory"]
    categories = sorted(p for p in skill_root.iterdir() if p.is_dir() and not p.name.startswith("."))
    skill_files = []
    seen: set[str] = set()

    for category in categories:
        if not (category / "README.md").is_file():
            add(category, "missing category README.md")
        for directory in sorted(p for p in category.iterdir() if p.is_dir() and not p.name.startswith(".")):
            skill = directory / "SKILL.md"
            if not skill.is_file():
                add(directory, "missing SKILL.md")
                continue
            skill_files.append(skill)

            try:
                data = read_frontmatter(skill)
                name = data.get("name")
                description = data.get("description")
                if not isinstance(name, str) or len(name) > 64 or not NAME.fullmatch(name):
                    add(skill, "name must be 1–64 lowercase alphanumeric/hyphen characters")
                else:
                    if name != directory.name:
                        add(skill, "frontmatter name must match directory name")
                    if name in seen:
                        add(skill, f"duplicate skill name: {name}")
                    seen.add(name)
                if not isinstance(description, str) or not description.strip() or len(description) > 1024:
                    add(skill, "description must be a non-empty string (maximum 1024 characters)")
            except (OSError, UnicodeError, yaml.YAMLError, ValueError) as exc:
                add(skill, str(exc))

            manifest = directory / "agents" / "openai.yaml"
            try:
                obj = parse_mapping(manifest.read_text(encoding="utf-8"))
                interface = obj.get("interface")
                if not isinstance(interface, dict):
                    raise ValueError("missing interface mapping")
                for key in ("display_name", "short_description", "default_prompt"):
                    if not isinstance(interface.get(key), str) or not interface[key].strip():
                        add(manifest, f"missing or invalid {key}")
                for key in ("icon_small", "icon_large"):
                    icon = interface.get(key)
                    if not isinstance(icon, str) or not icon.strip():
                        add(manifest, f"missing or invalid {key}")
                        continue
                    icon_path = (directory / icon).resolve()
                    if Path(icon).is_absolute() or not icon_path.is_relative_to(directory.resolve()) or not icon_path.is_file():
                        add(manifest, f"{key} must reference an existing file inside the skill directory")
            except (OSError, UnicodeError, yaml.YAMLError, ValueError) as exc:
                add(manifest, str(exc))

    if not skill_files:
        errors.append("skills/: no skills found")

    # Validate ordinary inline relative paths in catalog documentation.
    documents = sorted(p for p in skill_root.rglob("*.md") if p.is_file())
    documents.extend(p for p in root.glob("*.md") if p.is_file())
    catalog_targets: dict[Path, set[Path]] = {}
    for document in documents:
        targets = set()
        try:
            for destination in inline_destinations(document.read_text(encoding="utf-8")):
                try:
                    target = local_target(root, document, destination)
                    if target is not None:
                        targets.add(target)
                        if not target.exists():
                            add(document, f"broken local link: {destination}")
                except ValueError as exc:
                    add(document, str(exc))
        except (OSError, UnicodeError) as exc:
            add(document, str(exc))
        catalog_targets[document] = targets

    if not catalog.is_file():
        add(catalog, "missing root catalog")
    for skill in skill_files:
        category_readme = skill.parent.parent / "README.md"
        for readme in (catalog, category_readme):
            if skill.resolve() not in catalog_targets.get(readme, set()):
                add(readme, f"missing direct catalog link to {skill.relative_to(root)}")

    # Optional local agent discovery links must remain relative and in-repository.
    discovery = root / ".agents" / "skills"
    if discovery.is_dir():
        for link in sorted(discovery.iterdir()):
            if link.is_symlink():
                target = link.resolve()
                if link.readlink().is_absolute() or not target.is_relative_to(root) or not (target / "SKILL.md").is_file():
                    add(link, "invalid local skill symlink")
    return sorted(set(errors))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    errors = validate(args.root)
    if errors:
        print("\n".join(errors))
        print(f"Catalog validation failed: {len(errors)} issue(s).")
        return 1
    print("Catalog validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
