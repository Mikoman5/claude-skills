#!/usr/bin/env python3
"""Summarise a codebase: languages and line counts, largest files, frameworks detected from
manifests, test layout, TODO/FIXME counts. Standard library only, read-only.

  py repo_map.py <path> [--top 15] [--json]
"""
import argparse
import json
import os
import re
import subprocess
import sys
from collections import Counter, defaultdict

SKIP_DIRS = {".git", "node_modules", "dist", "build", ".venv", "venv", "env", "__pycache__",
             ".next", ".nuxt", ".cache", "target", "vendor", "coverage", ".pytest_cache",
             ".mypy_cache", ".ruff_cache", ".tox", ".idea", ".vscode", "bin", "obj", ".gradle",
             "Pods", ".expo", ".turbo", ".svelte-kit", "site-packages", ".terraform"}
LANG = {".py": "Python", ".pyi": "Python", ".js": "JavaScript", ".mjs": "JavaScript",
        ".cjs": "JavaScript", ".jsx": "JavaScript (JSX)", ".ts": "TypeScript",
        ".tsx": "TypeScript (TSX)", ".go": "Go", ".rs": "Rust", ".java": "Java", ".kt": "Kotlin",
        ".kts": "Kotlin", ".cs": "C#", ".c": "C", ".h": "C/C++ header", ".cpp": "C++", ".cc": "C++",
        ".hpp": "C++ header", ".swift": "Swift", ".m": "Objective-C", ".php": "PHP", ".rb": "Ruby",
        ".scala": "Scala", ".dart": "Dart", ".lua": "Lua", ".r": "R", ".jl": "Julia",
        ".sql": "SQL", ".sh": "Shell", ".bash": "Shell", ".ps1": "PowerShell", ".html": "HTML",
        ".css": "CSS", ".scss": "SCSS", ".less": "Less", ".vue": "Vue", ".svelte": "Svelte",
        ".yml": "YAML", ".yaml": "YAML", ".toml": "TOML", ".tf": "Terraform", ".proto": "Protobuf",
        ".graphql": "GraphQL", ".md": "Markdown", ".ipynb": "Jupyter"}
NOT_CODE = {"Markdown", "YAML", "TOML", "HTML", "CSS", "SCSS", "Less", "Jupyter"}
TEST_RE = re.compile(r"(^test_.*\.py$|_test\.(py|go|exs)$|\.(test|spec)\.[cm]?[jt]sx?$|_spec\.rb$|_test\.rb$"
                     r"|Tests?\.(java|kt|cs|php|swift)$)")
TODO_RE = re.compile(r"(#|//|/\*|--|<!--|\*)\s*(TODO|FIXME|HACK|XXX)\b")  # in comments only
PY_HINTS = ["fastapi", "django", "flask", "starlette", "sqlalchemy", "alembic", "pydantic",
            "celery", "rq", "arq", "redis", "psycopg", "asyncpg", "pytest", "anthropic", "openai",
            "langchain", "llama-index", "torch", "tensorflow", "scikit-learn", "pandas", "polars",
            "numpy", "uvicorn", "gunicorn", "httpx", "requests", "apscheduler", "stripe", "boto3"]
JS_HINTS = ["react", "react-dom", "next", "vite", "vue", "nuxt", "svelte", "@sveltejs/kit",
            "angular", "@angular/core", "express", "fastify", "@nestjs/core", "typescript",
            "tailwindcss", "@tanstack/react-query", "redux", "@reduxjs/toolkit", "zustand",
            "react-router-dom", "react-router", "vitest", "jest", "playwright", "@playwright/test",
            "cypress", "eslint", "prisma", "drizzle-orm", "@capacitor/core", "react-native", "expo",
            "@anthropic-ai/sdk", "openai", "leaflet", "@xyflow/react", "workbox-window",
            "vite-plugin-pwa", "socket.io", "graphql", "zod"]


# Windows cloud placeholders (OneDrive, Dropbox, iCloud "files on demand"): opening one downloads
# it, which can hang for minutes. Skip them.
CLOUD_ONLY = 0x00400000 | 0x00040000 | 0x00001000  # RECALL_ON_DATA_ACCESS, RECALL_ON_OPEN, OFFLINE


def cloud_only(path):
    try:
        return bool(getattr(os.stat(path), "st_file_attributes", 0) & CLOUD_ONLY)
    except OSError:
        return True


def count_lines(path):
    try:
        if os.path.getsize(path) > 2_000_000:
            return 0, 0
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            text = f.read()
    except OSError:
        return 0, 0
    return text.count("\n") + (1 if text and not text.endswith("\n") else 0), len(
        TODO_RE.findall(text))


def detect(root, files):
    found = defaultdict(set)
    for rel in files:
        name = os.path.basename(rel).lower()
        full = os.path.join(root, rel)
        if cloud_only(full):
            continue
        try:
            if name == "package.json":
                with open(full, encoding="utf-8", errors="ignore") as fh:
                    d = json.load(fh)
                deps = {**d.get("dependencies", {}), **d.get("devDependencies", {})}
                for h in JS_HINTS:
                    if h in deps:
                        found["JavaScript/TypeScript"].add("%s %s" % (h, deps[h]))
            elif name == "pyproject.toml" or (name.startswith("requirements") and name.endswith(".txt")):
                with open(full, encoding="utf-8", errors="ignore") as fh:
                    text = fh.read().lower()
                for h in PY_HINTS:
                    m = re.search(r"^[\s\"']*%s(?![\w-])(\[[^\]]*\])?\s*([<>=~!]=?\s*[\w.*]+)?" % re.escape(h), text, re.M)
                    if m:
                        found["Python"].add(h + ((" " + m.group(2).replace(" ", "")) if m.group(2) else ""))
            elif name in ("go.mod", "cargo.toml", "pom.xml", "build.gradle", "build.gradle.kts",
                          "gemfile", "composer.json", "pubspec.yaml", "mix.exs", "package.swift"):
                found["Manifests"].add(rel)
            elif name == "dockerfile" or name.endswith(".dockerfile"):
                found["Infrastructure"].add("Dockerfile: " + rel)
            elif re.match(r"^(docker-)?compose(\.[\w-]+)?\.ya?ml$", name):
                found["Infrastructure"].add("Compose: " + rel)
            elif name.endswith(".conf") and "nginx" in rel.lower():
                found["Infrastructure"].add("Nginx: " + rel)
            elif rel.replace("\\", "/").startswith(".github/workflows/"):
                found["CI"].add(rel)
            elif name in ("alembic.ini", ".gitlab-ci.yml", "jenkinsfile", "vercel.json",
                          "netlify.toml", "fly.toml", "render.yaml", "serverless.yml"):
                found["Infrastructure"].add(rel)
            elif name in ("claude.md", "agents.md", ".cursorrules"):
                found["AI agent instructions"].add(rel)
        except (OSError, ValueError):
            continue
    return {k: sorted(v) for k, v in found.items()}


def list_files(root):
    """Files git tracks or would track (respects .gitignore, skips worktrees and build output).
    Falls back to walking the folder when it isn't a git repository."""
    try:
        # fsmonitor off: a hostile repo's .git/config could otherwise run a command
        out = subprocess.run(["git", "-c", "core.fsmonitor=false", "-C", root,
                              "ls-files", "-co", "--exclude-standard", "-z"],
                             capture_output=True, timeout=60)
        if out.returncode == 0:
            files = [f for f in out.stdout.decode("utf-8", "replace").split("\0") if f]
            return [f.replace("/", os.sep) for f in files
                    if not any(part in SKIP_DIRS for part in f.split("/")[:-1])]
    except (OSError, subprocess.SubprocessError):
        pass
    found = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS and not d.endswith(".egg-info")]
        found += [os.path.relpath(os.path.join(dirpath, fn), root) for fn in filenames]
    return found


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("path", nargs="?", default=".")
    p.add_argument("--top", type=int, default=15)
    p.add_argument("--json", action="store_true")
    a = p.parse_args()
    root = os.path.abspath(a.path)
    if not os.path.isdir(root):
        sys.exit("Not a folder: " + root)

    lines, nfiles, todos = Counter(), Counter(), Counter()
    sizes, tests, test_dirs, all_files = [], Counter(), Counter(), []
    skipped_cloud = 0
    for rel in list_files(root):
        full = os.path.join(root, rel)
        fn = os.path.basename(rel)
        all_files.append(rel)
        lang = LANG.get(os.path.splitext(fn)[1].lower())
        if not lang:
            continue
        if cloud_only(full):
            skipped_cloud += 1
            continue
        n, t = count_lines(full)
        lines[lang] += n
        nfiles[lang] += 1
        todos[lang] += t
        if lang not in NOT_CODE:
            sizes.append((n, rel))
        if TEST_RE.search(fn):
            tests[lang] += 1
            test_dirs[rel.replace("\\", "/").split("/")[0]] += 1

    code_lines = sum(v for k, v in lines.items() if k not in NOT_CODE)
    result = {
        "root": root,
        "languages": [{"language": k, "files": nfiles[k], "lines": v, "todo_fixme": todos[k]}
                      for k, v in lines.most_common()],
        "code_lines": code_lines,
        "largest_files": [{"lines": n, "file": f} for n, f in sorted(sizes, reverse=True)[:a.top]],
        "detected": detect(root, all_files),
        "test_files": dict(tests),
        "test_locations": dict(test_dirs.most_common(10)),
        "skipped_cloud_only_files": skipped_cloud,
    }
    if a.json:
        print(json.dumps(result, indent=2))
        return
    print("Repository: %s" % root)
    print("Code lines (excluding docs, config, styles): {:,}\n".format(code_lines))
    print("%-20s %7s %10s %6s" % ("Language", "Files", "Lines", "TODO"))
    for r in result["languages"]:
        print("%-20s %7d %10s %6d" % (r["language"], r["files"], "{:,}".format(r["lines"]), r["todo_fixme"]))
    print("\nLargest code files (candidates to split, and where bugs hide):")
    for r in result["largest_files"]:
        print("  {:>7,}  {}".format(r["lines"], r["file"]))
    for k, v in result["detected"].items():
        print("\n%s:" % k)
        for item in v[:40]:
            print("  " + item)
    print("\nTest files by language: " + (", ".join("%s %d" % kv for kv in tests.items()) or "none found"))
    if test_dirs:
        print("Where tests live: " + ", ".join("%s (%d)" % kv for kv in test_dirs.most_common(10)))
    print("\nSkipped folders: dependencies, builds, caches and virtual environments.")
    if skipped_cloud:
        print("Skipped %d cloud-only files (not downloaded to this computer)." % skipped_cloud)


if __name__ == "__main__":
    main()
