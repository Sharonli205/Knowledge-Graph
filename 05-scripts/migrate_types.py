#!/usr/bin/env python3
"""Migrate the legacy 8-type KU taxonomy to the manual's 15 types.

Reads only the legacy My-Agent JSONL. Writes a migration ledger and a review queue.
No legacy files are modified.
"""
import argparse
import collections
import json
import sys
from pathlib import Path

NEW_ROOT = Path(__file__).resolve().parents[1]
OLD_ROOT = NEW_ROOT.parent / "My-Agent"

TYPES = [
    "person", "family", "institution", "political_entity", "civilization",
    "culture", "place", "building", "work", "publication", "archive",
    "term", "concept", "event", "procedure",
]

# Controlled sub-types for the new taxonomy. Directly migrated types reuse
# the legacy list where it is still valid.
NEW_SUBTYPES = {
    "person": {
        "designer", "architect", "craftsman", "artist", "engineer", "theorist",
        "educator", "patron", "official", "entrepreneur", "archaeologist",
        "curator", "conservator", "publisher", "inventor", "missionary", "writer",
        "filmmaker", "photographer", "clergy", "religious_leader", "scholar",
        "political_leader", "theatre_director", "other",
    },
    "family": {"kinship", "lineage", "dynasty", "other"},
    "institution": {
        "school", "university", "academy", "company", "firm", "workshop", "studio",
        "association", "society", "guild", "museum", "gallery", "archive", "library",
        "government_agency", "ministry", "publisher", "newspaper", "journal_publisher",
        "exhibition_organizer", "research_institute", "foundation", "political_party",
        "international_organization", "religious_community", "social_service",
        "design_team", "performance_venue", "media_unit", "research_group", "other",
    },
    "political_entity": {
        "empire", "kingdom", "city_state", "republic", "federation", "colony",
        "protectorate", "theocracy", "other",
    },
    "civilization": {"ancient", "classical", "medieval", "modern", "other"},
    "culture": {"style", "movement", "tradition", "religion", "other"},
    "place": {"city", "site", "region", "modern_anchor", "other"},
    "building": {
        "religious", "civic", "domestic", "industrial", "commercial",
        "educational", "exhibition", "transport", "other",
    },
    "work": {
        "interior", "furniture", "product", "graphic", "poster", "textile",
        "ceramic", "metalwork", "glass", "jewelry", "vehicle", "artifact",
        "exhibition_design", "typography", "book_design", "weapon", "machine",
        "sculpture", "painting", "monument", "calligraphy", "system", "shelter",
        "other",
    },
    "publication": {
        "monograph", "book", "journal", "periodical", "article", "manifesto",
        "catalog", "textbook", "design_manual", "pamphlet", "religious_text",
        "reference_work", "series", "album", "other",
    },
    "archive": {"manuscript", "document", "record", "other"},
    "term": {
        "classification", "period", "object_type", "role", "material_term",
        "technique_term", "script", "typeface", "calligraphic_style",
        "typographic_term", "other",
    },
    "concept": {"concept", "principle", "theory", "ideology", "other"},
    "event": {
        "exhibition", "world_fair", "war", "revolution", "founding", "closure",
        "conference", "competition", "publication_event", "political_event",
        "military_event", "economic_event", "natural_disaster", "scientific_project",
        "social_movement", "cultural_event", "technological_event", "other",
    },
    "procedure": {
        "craft_technique", "manufacturing_process", "design_method",
        "construction_method", "teaching_method", "printing_process",
        "finishing_process", "mechanical_process", "military_technique",
        "propaganda_technique", "retail_method", "research_method",
        "photographic_process", "food_process", "logistics_process",
        "script_reform", "other",
    },
}


def classify(old_type, old_sub_type):
    """Return (new_type, new_sub_type, rule, confidence, review_status)."""
    if old_type in ("person", "institution", "event", "procedure"):
        return old_type, old_sub_type, f"direct:{old_type}", "high", "auto"

    if old_type == "place":
        if old_sub_type == "polity":
            return "political_entity", "other", "place.polity->political_entity", "high", "sub_type_pending"
        if old_sub_type == "cultural_region":
            return "civilization", "other", "place.cultural_region->civilization", "low", "pending"
        if old_sub_type in ("city", "site", "modern_anchor"):
            return "place", old_sub_type, f"place.{old_sub_type}->place", "high", "auto"
        return "place", "other", "place.other->place", "medium", "pending"

    if old_type == "work":
        if old_sub_type == "building":
            return "building", "other", "work.building->building", "high", "sub_type_pending"
        return "work", old_sub_type, "work->work", "high", "auto"

    if old_type == "publication":
        if old_sub_type == "manuscript":
            return "archive", "manuscript", "publication.manuscript->archive", "high", "auto"
        return "publication", old_sub_type, "publication->publication", "high", "auto"

    if old_type == "term":
        if old_sub_type in ("style", "movement"):
            return "culture", old_sub_type, f"term.{old_sub_type}->culture", "medium", "pending"
        if old_sub_type in ("concept", "principle", "theory"):
            return "concept", old_sub_type, f"term.{old_sub_type}->concept", "medium", "pending"
        if old_sub_type == "culture":
            return "culture", "tradition", "term.culture->culture", "medium", "pending"
        return "term", old_sub_type, "term->term", "high", "auto"

    return "term", "other", f"unknown:{old_type}", "low", "pending"


def main(argv=None):
    parser = argparse.ArgumentParser(description="Migrate 8-type KUs to the manual's 15 types.")
    parser.add_argument("--old", default=str(OLD_ROOT / "04-knowledge/units/all-ku.jsonl"))
    parser.add_argument("--out", default=str(NEW_ROOT / "04-processing/migration"))
    parser.add_argument("--quiet", action="store_true")
    args = parser.parse_args(argv)
    if not Path(args.old).exists():
        print("旧 My-Agent 已移除；请用 --old 指定快照路径。", file=sys.stderr)
        return 1

    rows = [json.loads(line) for line in Path(args.old).read_text(encoding="utf-8").splitlines() if line.strip()]
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    ledger = []
    for r in rows:
        new_type, new_sub_type, rule, confidence, review = classify(r.get("type"), r.get("sub_type"))
        if new_sub_type not in NEW_SUBTYPES[new_type]:
            new_sub_type = "other"
        ledger.append({
            "ku_id": r.get("ku_id"),
            "name_zh": r.get("name_zh"),
            "name_en": r.get("name_en"),
            "chapters": r.get("chapters", []),
            "mention_count": r.get("mention_count", 0),
            "old_type": r.get("type"),
            "old_sub_type": r.get("sub_type"),
            "new_type": new_type,
            "new_sub_type": new_sub_type,
            "rule": rule,
            "confidence": confidence,
            "review_status": review,
        })

    (out / "type-map.jsonl").write_text(
        "\n".join(json.dumps(x, ensure_ascii=False) for x in ledger) + "\n",
        encoding="utf-8",
    )
    review = [x for x in ledger if x["review_status"] != "auto"]
    (out / "review-queue.jsonl").write_text(
        "\n".join(json.dumps(x, ensure_ascii=False) for x in review) + "\n",
        encoding="utf-8",
    )

    counts = collections.Counter(x["new_type"] for x in ledger)
    lines = ["# 类型迁移计数", "", "| 新类型 | 数量 |", "|---|---:|"]
    for t in TYPES:
        lines.append(f"| `{t}` | {counts.get(t, 0)} |")
    lines.append(f"| **合计** | **{len(ledger)}** |")
    lines.append("")
    lines.append(f"待复核：{len(review)} 条。")
    (out / "type-counts.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    if not args.quiet:
        print(json.dumps({
            "total": len(ledger),
            "counts": {t: counts.get(t, 0) for t in TYPES},
            "review": len(review),
            "out": str(out),
        }, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
