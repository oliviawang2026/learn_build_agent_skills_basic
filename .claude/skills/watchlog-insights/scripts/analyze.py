#!/usr/bin/env python3
"""
Aggregate stats from extracted watchlog records.

Usage:
    python analyze.py <path-to-jsonl>

Reads one JSON record per line from the input file.
Writes a single JSON object (aggregated stats) to stdout.

Stdlib only — no external dependencies.
"""
import sys
import json
from collections import defaultdict, Counter
from datetime import date
from statistics import mean


def parse_iso_date(s):
    if not s:
        return None
    try:
        return date.fromisoformat(s)
    except (ValueError, TypeError):
        return None


def avg(values):
    return round(mean(values), 2) if values else None


def main(input_path):
    records = []
    with open(input_path) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            records.append(json.loads(line))

    # ---------- Summary ----------
    total = len(records)
    kind_counter = Counter(r.get("kind", "unknown") for r in records)
    finished_count = sum(1 for r in records if r.get("finished", True))
    dnf_count = total - finished_count
    rewatches = sum(1 for r in records if r.get("rewatch", False))

    dates = sorted(d for d in (parse_iso_date(r.get("watched_at")) for r in records) if d)
    date_range = (
        [dates[0].isoformat(), dates[-1].isoformat()] if dates else None
    )
    longest_gap_days = 0
    if len(dates) > 1:
        longest_gap_days = max(
            (dates[i + 1] - dates[i]).days for i in range(len(dates) - 1)
        )

    # ---------- By month ----------
    by_month_buckets = defaultdict(list)
    for r in records:
        d = parse_iso_date(r.get("watched_at"))
        if d:
            by_month_buckets[d.strftime("%Y-%m")].append(r)
    by_month = [
        {
            "month": m,
            "count": len(bucket),
            "avg_rating": avg([r["rating"] for r in bucket if r.get("rating") is not None]),
        }
        for m, bucket in sorted(by_month_buckets.items())
    ]

    # ---------- By genre ----------
    genre_buckets = defaultdict(list)
    for r in records:
        for g in (r.get("genres") or []):
            genre_buckets[g.lower().strip()].append(r)
    by_genre = [
        {
            "genre": g,
            "count": len(bucket),
            "avg_rating": avg([r["rating"] for r in bucket if r.get("rating") is not None]),
        }
        for g, bucket in genre_buckets.items()
    ]
    by_genre.sort(key=lambda x: (-(x["avg_rating"] or 0), -x["count"]))

    # ---------- By who_with ----------
    who_buckets = defaultdict(list)
    for r in records:
        who_buckets[r.get("who_with") or "unknown"].append(r)
    by_who_with = [
        {
            "with": w,
            "count": len(bucket),
            "avg_rating": avg([r["rating"] for r in bucket if r.get("rating") is not None]),
        }
        for w, bucket in who_buckets.items()
    ]
    by_who_with.sort(key=lambda x: -x["count"])

    # ---------- Top / lowest rated ----------
    rated = [r for r in records if r.get("rating") is not None]
    rated_sorted = sorted(rated, key=lambda r: -r["rating"])
    top_rated = [
        {"title": r.get("title"), "rating": r["rating"], "kind": r.get("kind")}
        for r in rated_sorted[:3]
    ]
    lowest_rated = [
        {"title": r.get("title"), "rating": r["rating"], "kind": r.get("kind")}
        for r in rated_sorted[-3:]
    ]

    # ---------- Themes ----------
    theme_buckets = defaultdict(list)
    for r in records:
        for t in (r.get("themes") or []):
            theme_buckets[t.lower().strip()].append(r)

    recurring_themes = []
    for t, bucket in theme_buckets.items():
        if len(bucket) >= 2:
            recurring_themes.append(
                {
                    "theme": t,
                    "count": len(bucket),
                    "avg_rating": avg(
                        [r["rating"] for r in bucket if r.get("rating") is not None]
                    ),
                }
            )
    recurring_themes.sort(key=lambda x: (-x["count"], -(x["avg_rating"] or 0)))

    # Underrated seeds: rating >= 8, AND at least one theme that's rare in the set
    # (appears in <= 1 record total — i.e., only this one).
    underrated_seeds = []
    for r in records:
        rating = r.get("rating")
        if rating is None or rating < 8:
            continue
        rare = [
            t for t in (r.get("themes") or [])
            if len(theme_buckets[t.lower().strip()]) <= 1
        ]
        if rare:
            underrated_seeds.append(
                {
                    "title": r.get("title"),
                    "rating": rating,
                    "rare_themes": rare,
                }
            )

    output = {
        "summary": {
            "total_entries": total,
            "by_kind": dict(kind_counter),
            "finished_count": finished_count,
            "dnf_count": dnf_count,
            "rewatches": rewatches,
            "dated_entries": len(dates),
            "date_range": date_range,
            "longest_gap_days": longest_gap_days,
        },
        "by_month": by_month,
        "by_genre": by_genre,
        "by_who_with": by_who_with,
        "top_rated": top_rated,
        "lowest_rated": lowest_rated,
        "recurring_themes": recurring_themes,
        "underrated_seeds": underrated_seeds,
    }

    print(json.dumps(output, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python analyze.py <path-to-jsonl>", file=sys.stderr)
        sys.exit(1)
    main(sys.argv[1])
