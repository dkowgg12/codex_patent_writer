#!/usr/bin/env python3
"""Create and maintain replayable patent drafting workspaces.

This script is intentionally dependency-free. It creates a standard project
folder, copies Markdown templates, appends review logs, and creates snapshots.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import re
import shutil
from pathlib import Path
from typing import Dict
try:
    from zoneinfo import ZoneInfo
except Exception:  # pragma: no cover
    ZoneInfo = None

ROOT = Path(__file__).resolve().parent.parent
TEMPLATES = ROOT / "assets" / "templates"

STAGE_FILES: Dict[str, str] = {
    "01": "01_problem_definition_card.md",
    "02": "02_prior_art_search_report.md",
    "03": "03_innovation_opportunity_and_solution_pool.md",
    "04": "04_debate_redteam_boundary_log.md",
    "05": "05_candidate_scoring_screening.md",
    "06": "06_engineering_design_document.md",
    "07": "07_claims_layout.md",
    "08": "08_specification_and_abstract.md",
    "09": "09_drawings_plan_and_marks.md",
    "10": "10_submission_package_index.md",
    "11": "11_quality_review_checklist.md",
    "12": "12_execution_cadence_and_meeting_plan.md",
    "13": "13_patent_portfolio_layout.md",
}


def now() -> str:
    """Return an ISO timestamp. Default timezone is Asia/Shanghai; override with PATENT_TZ."""
    tz_name = os.environ.get("PATENT_TZ", "Asia/Shanghai")
    if ZoneInfo is not None:
        try:
            return dt.datetime.now(ZoneInfo(tz_name)).isoformat(timespec="seconds")
        except Exception:
            pass
    return dt.datetime.now().astimezone().isoformat(timespec="seconds")


def slugify(title: str) -> str:
    ascii_slug = re.sub(r"[^a-zA-Z0-9]+", "-", title).strip("-").lower()
    if ascii_slug:
        return ascii_slug[:48]
    digest = hashlib.sha1(title.encode("utf-8")).hexdigest()[:8]
    return f"patent-project-{digest}"


def render_template(name: str, replacements: dict[str, str]) -> str:
    path = TEMPLATES / name
    if not path.exists():
        raise FileNotFoundError(f"Template not found: {path}")
    text = path.read_text(encoding="utf-8")
    for key, value in replacements.items():
        text = text.replace("{{" + key + "}}", value)
    return text


def ensure_logs(project_dir: Path):
    logs = project_dir / "logs"
    logs.mkdir(parents=True, exist_ok=True)
    mapping = {
        "worklog.md": "logs_worklog.md",
        "decision-log.md": "logs_decision-log.md",
        "review-log.md": "logs_review-log.md",
    }
    for dest, template in mapping.items():
        p = logs / dest
        if not p.exists():
            p.write_text(render_template(template, {}), encoding="utf-8")


def init_project(args):
    title = args.title.strip()
    if not title:
        raise SystemExit("--title is required")
    project_id = args.project_id or f"{slugify(title)}-{dt.datetime.now().strftime('%Y%m%d-%H%M%S')}"
    base = Path(args.output).resolve()
    project_dir = base / project_id
    project_dir.mkdir(parents=True, exist_ok=False)

    for sub in ["artifacts", "final-package", "figures", "logs", "reviews", "sources/prior-art", "snapshots"]:
        (project_dir / sub).mkdir(parents=True, exist_ok=True)

    replacements = {
        "PROJECT_ID": project_id,
        "PROJECT_TITLE": title,
        "PROJECT_TYPE": args.type,
        "DATE": now(),
    }
    (project_dir / "00_project_brief.md").write_text(render_template("00_project_brief.md", replacements), encoding="utf-8")
    ensure_logs(project_dir)

    for stage, file_name in STAGE_FILES.items():
        (project_dir / "artifacts" / file_name).write_text(render_template(file_name, {"DATE": now()}), encoding="utf-8")

    manifest = {
        "project_id": project_id,
        "project_title": title,
        "project_type": args.type,
        "created_at": now(),
        "updated_at": now(),
        "status": "active",
        "stages": {stage: {"status": "pending", "artifact": f"artifacts/{file_name}"} for stage, file_name in STAGE_FILES.items()},
    }
    (project_dir / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    append_worklog(project_dir, "00", "init", f"Project initialized: {title}")
    print(project_dir)


def append_worklog(project_dir: Path, stage: str, action: str, summary: str):
    ensure_logs(project_dir)
    with (project_dir / "logs" / "worklog.md").open("a", encoding="utf-8") as f:
        f.write(f"| {now()} | {stage} | {action} |  | {summary.replace('|', '/')} | Codex |\n")


def append_review_log(project_dir: Path, stage: str, summary: str):
    ensure_logs(project_dir)
    with (project_dir / "logs" / "review-log.md").open("a", encoding="utf-8") as f:
        f.write(f"| {now()} | {stage} | 复盘 | {summary.replace('|', '/')} | 待跟进 |\n")
    review_file = project_dir / "reviews" / f"stage-{stage}-retrospective.md"
    if not review_file.exists():
        review_file.write_text(f"# Stage {stage} Retrospective\n\n", encoding="utf-8")
    with review_file.open("a", encoding="utf-8") as f:
        f.write(f"\n## {now()}\n\n{summary}\n")


def create_stage(args):
    project_dir = Path(args.project_dir).resolve()
    if not project_dir.exists():
        raise SystemExit(f"Project dir not found: {project_dir}")
    stage = str(args.stage).zfill(2)
    file_name = STAGE_FILES.get(stage)
    if not file_name:
        raise SystemExit(f"Unknown stage: {stage}. Expected 01-13.")
    dest = project_dir / "artifacts" / file_name
    if dest.exists() and not args.force:
        print(dest)
        return
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(render_template(file_name, {"DATE": now()}), encoding="utf-8")
    append_worklog(project_dir, stage, "stage-template", f"Created {dest.relative_to(project_dir)}")
    print(dest)


def log(args):
    project_dir = Path(args.project_dir).resolve()
    append_review_log(project_dir, str(args.stage).zfill(2), args.summary)
    append_worklog(project_dir, str(args.stage).zfill(2), "review-log", args.summary)
    print(project_dir / "logs" / "review-log.md")


def snapshot(args):
    project_dir = Path(args.project_dir).resolve()
    snap_root = project_dir / "snapshots" / dt.datetime.now().strftime("%Y%m%d-%H%M%S")
    snap_root.mkdir(parents=True, exist_ok=False)
    for item in ["00_project_brief.md", "manifest.json"]:
        src = project_dir / item
        if src.exists():
            shutil.copy2(src, snap_root / item)
    for folder in ["artifacts", "final-package", "figures", "logs", "reviews"]:
        src = project_dir / folder
        if src.exists():
            shutil.copytree(src, snap_root / folder)
    append_worklog(project_dir, "00", "snapshot", f"Created snapshot {snap_root.name}")
    print(snap_root)


def status(args):
    project_dir = Path(args.project_dir).resolve()
    manifest = project_dir / "manifest.json"
    if manifest.exists():
        print(manifest.read_text(encoding="utf-8"))
    else:
        artifacts = sorted(str(p.relative_to(project_dir)) for p in (project_dir / "artifacts").glob("*.md"))
        print(json.dumps({"project_dir": str(project_dir), "artifacts": artifacts}, ensure_ascii=False, indent=2))


def main():
    parser = argparse.ArgumentParser(description="Manage patent drafting project artifacts")
    sub = parser.add_subparsers(required=True)

    p = sub.add_parser("init", help="Initialize a patent drafting workspace")
    p.add_argument("--title", required=True)
    p.add_argument("--type", default="invention", choices=["invention", "utility-model", "both", "unknown"])
    p.add_argument("--project-id")
    p.add_argument("--output", default="patent-workspace")
    p.set_defaults(func=init_project)

    p = sub.add_parser("stage", help="Create or refresh a stage template")
    p.add_argument("--project-dir", required=True)
    p.add_argument("--stage", required=True)
    p.add_argument("--force", action="store_true")
    p.set_defaults(func=create_stage)

    p = sub.add_parser("log", help="Append a retrospective log entry")
    p.add_argument("--project-dir", required=True)
    p.add_argument("--stage", required=True)
    p.add_argument("--summary", required=True)
    p.set_defaults(func=log)

    p = sub.add_parser("snapshot", help="Create a replayable snapshot")
    p.add_argument("--project-dir", required=True)
    p.set_defaults(func=snapshot)

    p = sub.add_parser("status", help="Print manifest/status")
    p.add_argument("--project-dir", required=True)
    p.set_defaults(func=status)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
