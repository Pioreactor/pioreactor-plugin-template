#!/usr/bin/env python3
"""Compare plugin development tooling without importing or executing plugin code."""

import argparse
import configparser
import re
import tomllib
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


def mypy_settings(repo: Path) -> tuple[str, str, str]:
    path = repo / ".pre-commit-config.yaml"
    if not path.is_file():
        return "", "", ""
    config = yaml.safe_load(path.read_text())
    default = config.get("default_language_version", {}).get("python", "")
    for group in config["repos"]:
        for hook in group["hooks"]:
            if hook["id"] == "mypy":
                deps = hook.get("additional_dependencies", [])
                pin = next((dep for dep in deps if dep.startswith("pioreactor==")), "")
                return group.get("rev", ""), hook.get("language_version", default), pin
    return "", "", ""


def has_testpaths(repo: Path) -> bool:
    for filename, section in (("pytest.ini", "pytest"), ("setup.cfg", "tool:pytest")):
        cfg = configparser.ConfigParser(interpolation=None)
        cfg.read(repo / filename)
        if cfg.get(section, "testpaths", fallback="").strip():
            return True
    for filename in ("pytest.toml", "pyproject.toml"):
        path = repo / filename
        if path.is_file():
            data = tomllib.loads(path.read_text())
            config = data.get("tool", data).get("pytest", {})
            if config.get("ini_options", config).get("testpaths"):
                return True
    return False


def differences(repo: Path, reference: Path = ROOT) -> list[str]:
    if not repo.is_dir():
        return ["directory not found"]
    issues = []
    for label, expected, actual in zip(
        ("mypy revision", "hook Python", "hook dependency"),
        mypy_settings(reference),
        mypy_settings(repo),
        strict=True,
    ):
        if actual != expected:
            issues.append(f"{label} {actual or 'missing'} (expected {expected})")
    if not has_testpaths(repo):
        issues.append("missing pytest testpaths")
    makefile = repo / "Makefile"
    text = makefile.read_text() if makefile.is_file() else ""
    missing = [
        target
        for target in ("install", "test", "check", "build")
        if not re.search(rf"^{target}\s*:", text, re.MULTILINE)
    ]
    if missing:
        issues.append("missing Make targets " + ", ".join(missing))
    workflows = repo / ".github" / "workflows"
    if not any(
        path.stem == "ci" and path.suffix in {".yml", ".yaml"}
        for path in workflows.glob("*")
    ):
        issues.append("missing ci.yml or ci.yaml")
    return issues


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plugins", nargs="+", type=Path)
    args = parser.parse_args()
    drift = False
    for repo in args.plugins:
        try:
            issues = differences(repo)
        except (
            OSError,
            ValueError,
            KeyError,
            TypeError,
            AttributeError,
            yaml.YAMLError,
            configparser.Error,
        ) as exc:
            issues = [f"cannot read configuration ({exc})"]
        print(repo, "—", " / ".join(issues) if issues else "OK")
        drift |= bool(issues)
    return int(drift)


if __name__ == "__main__":
    raise SystemExit(main())
