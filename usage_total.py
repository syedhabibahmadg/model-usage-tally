"""Aggregate exported model token usage by model."""
import argparse
from collections import defaultdict
import json
from pathlib import Path


def aggregate(lines):
    totals = defaultdict(lambda: {"input_tokens": 0, "output_tokens": 0, "requests": 0})
    for number, line in enumerate(lines, 1):
        if not line.strip():
            continue
        try:
            row = json.loads(line)
        except (ValueError, RecursionError):
            raise ValueError(f"line {number}: invalid JSON") from None
        model = row.get("model") if isinstance(row, dict) else None
        if not isinstance(model, str) or not model.strip():
            raise ValueError(f"line {number}: expected a nonempty model name")
        fields = ("input_tokens", "output_tokens")
        for key in fields:
            value = row.get(key)
            if type(value) is not int or value < 0:
                raise ValueError(f"line {number}: {key} must be a nonnegative integer")
        record = totals[model]
        record["requests"] += 1
        for key in fields:
            record[key] += row[key]
    return dict(totals)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        with args.file.open(encoding="utf-8-sig") as source:
            print(json.dumps(aggregate(source), indent=2, sort_keys=True))
    except (ValueError, OSError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
