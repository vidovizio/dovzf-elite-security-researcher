#!/usr/bin/env python3
"""CVSS 4.0 vector structure validator + qualitative band lookup.

Deliberately does NOT implement the FIRST CVSS 4.0 scoring formula:
numeric scores must come from the official FIRST calculator, or be
labelled hand-computed estimates in the worksheet (CVSS_4_REFERENCE.md).
This helper only checks that a vector string is well-formed and maps a
user-supplied score to its qualitative severity band.

Validation is strict (hardened in the Final Master Audit, 2026-12-10):
every segment must match KEY:VALUE exactly; malformed segments,
duplicate metrics and unknown metrics are rejected with a clean error
(no traceback); all 11 Base metrics must be present exactly once; and
every value must be in that metric's allowed set.

Usage:
  python3 cvss_helper.py "CVSS:4.0/AV:N/AC:L/AT:N/PR:L/UI:N/VC:H/VI:N/VA:N/SC:N/SI:N/SA:N" 7.1
"""
import math
import re
import sys

ALLOWED = {
    "AV": {"N", "A", "L", "P"},
    "AC": {"L", "H"},
    "AT": {"N", "P"},
    "PR": {"N", "L", "H"},
    "UI": {"N", "P", "A"},
    "VC": {"N", "L", "H"}, "VI": {"N", "L", "H"}, "VA": {"N", "L", "H"},
    "SC": {"N", "L", "H"}, "SI": {"N", "L", "H"}, "SA": {"N", "L", "H"},
}
ORDER = ["AV", "AC", "AT", "PR", "UI", "VC", "VI", "VA", "SC", "SI", "SA"]
SEGMENT_RE = re.compile(r"^([A-Z]{2}):([A-Z])$")


def parse_vector(vector: str):
    """Parse and strictly validate a CVSS 4.0 Base vector.

    Returns (metrics, None) on success or (None, error_message).
    """
    if not vector.startswith("CVSS:4.0/"):
        return None, "vector must start with 'CVSS:4.0/'"
    body = vector[len("CVSS:4.0/"):]
    if not body:
        return None, "vector has no metric segments"
    metrics = {}
    for segment in body.split("/"):
        match = SEGMENT_RE.match(segment)
        if not match:
            return None, (
                f"malformed metric segment: {segment!r} "
                "(expected KEY:VALUE, e.g. 'AV:N')"
            )
        key, value = match.groups()
        if key not in ALLOWED:
            return None, f"unknown metric: {key}"
        if key in metrics:
            return None, f"duplicate metric: {key}"
        if value not in ALLOWED[key]:
            allowed = ", ".join(sorted(ALLOWED[key]))
            return None, f"invalid value for {key}: {value} (allowed: {allowed})"
        metrics[key] = value
    missing = [k for k in ORDER if k not in metrics]
    if missing:
        return None, f"missing metrics: {', '.join(missing)}"
    return metrics, None


def band(score: float) -> str:
    if score <= 0.0:
        return "None"
    if score < 4.0:
        return "Low"
    if score < 7.0:
        return "Medium"
    if score < 9.0:
        return "High"
    return "Critical"


def main() -> int:
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    vector, score_s = sys.argv[1], sys.argv[2]
    _, error = parse_vector(vector)
    if error:
        print(f"ERROR: {error}")
        return 1
    try:
        score = float(score_s)
    except ValueError:
        print("ERROR: score must be numeric")
        return 1
    if not math.isfinite(score):
        print("ERROR: score must be finite")
        return 1
    if not 0.0 <= score <= 10.0:
        print("ERROR: score out of range 0.0-10.0")
        return 1
    print(f"Vector OK: {vector}")
    print(f"Score {score:.1f} -> qualitative band: {band(score)}")
    print("Note: numeric score accepted as supplied; verify it with the official FIRST CVSS 4.0 calculator.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
