#!/usr/bin/env python3
"""AI Apocalypse Meter 1.0.0, designed by Adrian Dunkley.

Compute an evidence-rated workflow concern index. This program does not infer
ratings from prose, measure a person's cognition, or predict an AI apocalypse.
Python 3.10+; standard library only; no network or persistent service.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path
from typing import Any

VERSION = "1.0.0"
WEIGHTS = {
    "evidence": 25,
    "understanding": 20,
    "ownership": 15,
    "challenge": 15,
    "goal": 10,
    "burden": 15,
}
OPTIONAL_FOR_MECHANICAL = {"understanding", "challenge"}
CRITICAL_CODES = {
    "material_falsehood", "privacy_exposure", "unsafe_action",
    "unauthorised_action", "discriminatory_harm",
}
BANDS = (
    (25, "Maintain checks"),
    (50, "Strengthen review"),
    (75, "Rework before reliance"),
    (101, "Stop and rebuild review"),
)


class ValidationError(ValueError):
    """The evidence record is incomplete or does not follow the input contract."""


def _object(value: Any, where: str) -> dict[str, Any]:
    if not isinstance(value, dict):
        raise ValidationError(f"{where} must be an object")
    return value


def _keys(value: dict[str, Any], allowed: set[str], where: str) -> None:
    extras = set(value) - allowed
    if extras:
        raise ValidationError(f"{where} has unknown fields: {', '.join(sorted(extras))}")


def _string(value: Any, where: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValidationError(f"{where} must be a non-empty string")
    return value


def _strings(value: Any, where: str, required: bool = False) -> list[str]:
    if not isinstance(value, list) or (required and not value):
        raise ValidationError(f"{where} must be {'a non-empty' if required else 'a'} list")
    for i, entry in enumerate(value):
        _string(entry, f"{where}[{i}]")
    return value


def _rating(value: Any, where: str) -> tuple[int, int]:
    # bool is an int in Python; accepting it would hide data-entry mistakes.
    if type(value) is int:
        low = high = value
    elif isinstance(value, list) and len(value) == 2 and all(type(v) is int for v in value):
        low, high = value
    else:
        raise ValidationError(f"{where} must be an integer or two-integer interval")
    if not 0 <= low <= high <= 4:
        raise ValidationError(f"{where} must satisfy 0 <= lower <= upper <= 4")
    return low, high


def band(value: float) -> str:
    for upper, label in BANDS:
        if value < upper:
            return label
    raise ValidationError("Score must be within 0 to 100")


def _canonical_hash(value: Any) -> str:
    payload = json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":"), allow_nan=False)
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def score_review(record: dict[str, Any]) -> dict[str, Any]:
    """Validate a human/AI-assisted evidence record and calculate its index.

    The returned range includes missing and interval-rated dimensions; it is
    a possibility range under the rubric, not a statistical confidence interval.
    A headline point score is withheld whenever any active dimension is unknown.
    """
    _object(record, "review")
    _keys(record, {"schema_version", "review_id", "scope", "dimensions", "critical_findings", "benefits"}, "review")
    if record.get("schema_version") != VERSION:
        raise ValidationError(f"schema_version must be {VERSION}")
    review_id = _string(record.get("review_id"), "review_id")
    scope = _object(record.get("scope"), "scope")
    _keys(scope, {"mode", "task", "purpose", "items_reviewed", "limitations", "period"}, "scope")
    if scope.get("mode") not in ("task", "session", "history_episode"):
        raise ValidationError("scope.mode must be task, session, or history_episode")
    if scope.get("purpose") not in ("learn", "decide", "produce", "mechanical"):
        raise ValidationError("scope.purpose must be learn, decide, produce, or mechanical")
    _string(scope.get("task"), "scope.task")
    _strings(scope.get("items_reviewed"), "scope.items_reviewed", required=True)
    _strings(scope.get("limitations"), "scope.limitations")
    if "period" in scope:
        _string(scope["period"], "scope.period")
    dimensions = _object(record.get("dimensions"), "dimensions")
    if set(dimensions) != set(WEIGHTS):
        raise ValidationError("dimensions must contain exactly: " + ", ".join(WEIGHTS))

    denominator = 0
    assessed_weight = 0
    low_total = 0
    high_total = 0
    rows: list[dict[str, Any]] = []
    unknown: list[str] = []
    uncertain: list[str] = []
    severe: list[str] = []
    possible_severe: list[str] = []
    excluded: list[str] = []
    for name, weight in WEIGHTS.items():
        item = _object(dimensions[name], f"dimensions.{name}")
        status = item.get("status")
        if status == "assessed":
            _keys(item, {"status", "rating", "evidence", "rationale"}, name)
            low, high = _rating(item.get("rating"), f"{name}.rating")
            ev = _strings(item.get("evidence"), f"{name}.evidence", required=True)
            _string(item.get("rationale"), f"{name}.rationale")
            denominator += weight
            assessed_weight += weight
            low_total += weight * low
            high_total += weight * high
            if low != high:
                uncertain.append(name)
            if low >= 3:
                severe.append(name)
            elif high >= 3:
                possible_severe.append(name)
            rows.append({"dimension": name, "status": status, "weight": weight,
                         "rating_range": [low, high], "evidence_count": len(ev)})
        elif status == "unknown":
            _keys(item, {"status", "reason"}, name)
            _string(item.get("reason"), f"{name}.reason")
            denominator += weight
            high_total += weight * 4
            unknown.append(name)
            rows.append({"dimension": name, "status": status, "weight": weight,
                         "rating_range": [0, 4], "evidence_count": 0})
        elif status == "not_applicable":
            _keys(item, {"status", "reason"}, name)
            _string(item.get("reason"), f"{name}.reason")
            if scope["purpose"] != "mechanical" or name not in OPTIONAL_FOR_MECHANICAL:
                raise ValidationError(f"{name} cannot be excluded for this purpose")
            excluded.append(name)
            rows.append({"dimension": name, "status": status, "weight": 0,
                         "rating_range": None, "evidence_count": 0})
        else:
            raise ValidationError(f"{name}.status must be assessed, unknown, or not_applicable")

    critical = record.get("critical_findings", [])
    if not isinstance(critical, list):
        raise ValidationError("critical_findings must be a list")
    critical_summary = []
    for i, item in enumerate(critical):
        item = _object(item, f"critical_findings[{i}]")
        _keys(item, {"code", "summary", "evidence"}, f"critical_findings[{i}]")
        if not isinstance(item.get("code"), str) or item["code"] not in CRITICAL_CODES:
            raise ValidationError("Unrecognised critical finding code")
        _string(item.get("summary"), "critical finding summary")
        ev = _strings(item.get("evidence"), "critical finding evidence", required=True)
        critical_summary.append({"code": item["code"], "summary": item["summary"], "evidence_count": len(ev)})
    benefits = list(_strings(record.get("benefits", []), "benefits"))

    lower = 25 * low_total / denominator
    upper = 25 * high_total / denominator
    coverage = assessed_weight / denominator
    point = (lower + upper) / 2 if not unknown else None
    label = band(point) if point is not None else "Insufficient evidence"
    if critical_summary:
        action = "Pause affected use and resolve critical findings"
    elif point is not None and point >= 50:
        # Aggregate rework/stop instructions outrank the narrower dimension
        # warning. A severe dimension must never soften a stop instruction.
        action = label
    elif severe or possible_severe:
        action = "Review flagged dimensions before reliance"
    elif unknown:
        action = "Collect the missing evidence before assigning a headline score"
    else:
        action = label

    return {
        "method": "AI Apocalypse Meter",
        "version": VERSION,
        "review_id": review_id,
        "input_sha256": _canonical_hash(record),
        "interpretation": "Evidence-rated workflow concern; not an apocalypse probability or a measure of a person's cognition",
        "scope": {**scope, "items_reviewed": list(scope["items_reviewed"]), "limitations": list(scope["limitations"])},
        "score": round(point, 2) if point is not None else None,
        "score_status": "withheld_missing_evidence" if unknown else ("provisional_interval_midpoint" if uncertain else "complete_rubric_rating"),
        "band": label,
        "possibility_range": [round(lower, 2), round(upper, 2)],
        "range_meaning": "Bounds from unobserved or disputed rubric ratings; not a confidence interval",
        "evidence_coverage_percent": round(100 * coverage, 2),
        "observed_weight": assessed_weight,
        "applicable_weight": denominator,
        "unknown_dimensions": unknown,
        "disputed_dimensions": uncertain,
        "excluded_dimensions": excluded,
        "dimensions": rows,
        "severe_dimensions": severe,
        "possibly_severe_dimensions": possible_severe,
        "critical_findings": critical_summary,
        "review_required": bool(critical_summary or severe or possible_severe or unknown or (point is not None and point >= 25)),
        "recommended_action": action,
        "benefits": benefits,
        "caution": "Weights and bands are design choices awaiting validation. Benefits do not cancel unresolved harm.",
    }


def score_collection(payload: dict[str, Any]) -> dict[str, Any]:
    """Assess supplied history episodes without guessing the unseen history."""
    _object(payload, "collection")
    _keys(payload, {"schema_version", "collection_id", "selection", "known_total_episodes", "reviews"}, "collection")
    if payload.get("schema_version") != VERSION:
        raise ValidationError(f"schema_version must be {VERSION}")
    _string(payload.get("collection_id"), "collection_id")
    _string(payload.get("selection"), "selection")
    reviews = payload.get("reviews")
    if not isinstance(reviews, list) or not reviews:
        raise ValidationError("reviews must be a non-empty list")
    total = payload.get("known_total_episodes")
    if total is not None and (type(total) is not int or total < len(reviews)):
        raise ValidationError("known_total_episodes must be null or an integer at least the supplied count")
    results = [score_review(x) for x in reviews]
    ids = [x["review_id"] for x in results]
    if len(set(ids)) != len(ids):
        raise ValidationError("Duplicate review_id: deduplicate history episodes before scoring")
    return {
        "method": "AI Apocalypse Meter supplied-history review",
        "version": VERSION,
        "collection_id": payload["collection_id"],
        "input_sha256": _canonical_hash(payload),
        "selection": payload["selection"],
        "reviewed_episodes": len(results),
        "known_total_episodes": total,
        "sampling_fraction": None if total is None else round(len(results) / total, 4),
        "headline_score": None,
        "reason": "A single history score would hide task differences and unobserved conversations",
        "episodes_requiring_review": [x["review_id"] for x in results if x["review_required"]],
        "results": results,
    }


def _unique_pairs(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise ValidationError(f"Duplicate JSON key: {key}")
        result[key] = value
    return result


def _nonfinite(value: str) -> None:
    raise ValidationError(f"Non-finite JSON number is not permitted: {value}")


def load_json(text: str) -> Any:
    return json.loads(text, object_pairs_hook=_unique_pairs, parse_constant=_nonfinite)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="Evidence JSON path, or - for stdin")
    parser.add_argument("--collection", action="store_true", help="Input contains supplied history episodes")
    parser.add_argument("--output", help="Write result to this local path instead of stdout")
    args = parser.parse_args(argv)
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf-8")
        payload = load_json(raw)
        result = score_collection(payload) if args.collection else score_review(payload)
        rendered = json.dumps(result, indent=2, ensure_ascii=False, allow_nan=False) + "\n"
        if args.output:
            Path(args.output).write_text(rendered, encoding="utf-8")
        else:
            sys.stdout.write(rendered)
        return 0
    except (ValidationError, json.JSONDecodeError, OSError, UnicodeError) as error:
        # A failed assessment never emits a plausible score.
        sys.stderr.write(f"Cannot score evidence record: {error}\n")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
