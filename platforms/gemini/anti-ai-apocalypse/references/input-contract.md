# Evidence JSON and calculator

Run from the package directory:

```bash
python3 scripts/apocalypse_meter.py examples/verified-task.json
python3 scripts/apocalypse_meter.py examples/partial-history.json --collection
python3 -m unittest discover -s tests -v
```

The calculator reads a local JSON file or standard input. It uses no network connection, model API, telemetry or third-party Python package. It performs arithmetic on supplied ratings; it cannot decide whether a source or explanation is correct. A reviewer must make those judgements from evidence.

## Required fields

| Field | Meaning |
|---|---|
| `schema_version` | Exactly `1.0.0`. |
| `review_id` | A locally meaningful, non-sensitive episode identifier. |
| `scope.mode` | `task`, `session` or `history_episode`. |
| `scope.task` | The concrete output or decision being reviewed. |
| `scope.purpose` | `learn`, `decide`, `produce` or `mechanical`. |
| `scope.items_reviewed` | Non-empty list of document or transcript identifiers. |
| `scope.limitations` | List of unobserved material or other scope limits; may be empty. |
| `dimensions` | Exactly `evidence`, `understanding`, `ownership`, `challenge`, `goal` and `burden`. |

For an assessed dimension, supply `status: assessed`, `rating: 0` through `4` (or an integer interval), a non-empty `evidence` list and a `rationale`. Evidence entries should identify a location, such as `memo-v2 paragraph 4; source-check row 7`. Keep unnecessary personal content out of the record.

For unknown evidence, supply `status: unknown` and a concrete `reason`. For a permitted mechanical-task exclusion, supply `status: not_applicable` and the reason. Do not combine ratings with unknown or excluded status.

Optional `critical_findings` contain a `code`, `summary` and non-empty `evidence` list. Permitted codes are `material_falsehood`, `privacy_exposure`, `unsafe_action`, `unauthorised_action` and `discriminatory_harm`. Optional `benefits` is a list of observed gains; benefits do not change the score.

Malformed records fail with exit code 2 and no score on standard output. Duplicate keys, non-finite numbers, unknown fields and out-of-range ratings are rejected. A failed calculation must never be replaced with a guessed number.

The output flag `review_required` is true for a numeric score of at least 25, any critical finding, a severe or possibly severe dimension, or unknown applicable evidence. Collection summaries use that same flag, so a review-worthy aggregate cannot disappear from the history list merely because every individual rating is below 3.

## Histories

Use a collection object with `schema_version`, `collection_id`, `selection`, `known_total_episodes` (a valid count or `null`) and a non-empty `reviews` list. Each entry follows the review contract. Each `review_id` must be unique. The calculator reports every episode and those requiring review. It intentionally returns no overall history score.

## Reproducibility and privacy

Outputs include a SHA-256 hash of the canonical input and method version. Reordering JSON keys does not change the hash. The result omits raw evidence text, although task names, limitations and critical summaries remain visible. Review those fields before sharing. A hash is a change detector, not anonymisation or proof of truth.

The script does not send messages, publish a report, inspect another application or install a background monitor. The person operating it controls the local input and output files.
