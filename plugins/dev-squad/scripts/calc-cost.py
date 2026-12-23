#!/usr/bin/env python3
import glob, json, os, sys

PRICES = {
    "opus":   {"in": 4.00, "out": 20.00, "cw": 5.00,  "cr": 0.20},
    "sonnet": {"in": 2.00, "out": 10.00, "cw": 2.50,  "cr": 0.10},
    "haiku":  {"in": 0.10, "out": 0.50,  "cw": 0.125, "cr": 0.01},
}

base = os.path.expanduser("~/.claude/projects")
files = sorted(glob.glob(f"{base}/**/*.jsonl", recursive=True), key=os.path.getmtime, reverse=True)
if not files:
    print("No session logs found.")
    sys.exit(0)

# Inspect the most recent session directory (main + subagent transcripts)
latest_dir = os.path.dirname(files[0])
totals = {k: {"in": 0, "out": 0, "cw": 0, "cr": 0} for k in PRICES}

for path in glob.glob(f"{latest_dir}/**/*.jsonl", recursive=True):
    if os.path.getmtime(files[0]) - os.path.getmtime(path) > 3600:
        continue
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            try:
                data = json.loads(line)
                msg = data.get("message", {})
                usage = msg.get("usage") or data.get("usage")
                model = (msg.get("model") or data.get("model") or "").lower()
                if not usage:
                    continue
                tier = next((t for t in PRICES if t in model), None)
                if tier:
                    totals[tier]["in"] += usage.get("input_tokens", 0)
                    totals[tier]["out"] += usage.get("output_tokens", 0)
                    totals[tier]["cw"] += usage.get("cache_creation_input_tokens", 0)
                    totals[tier]["cr"] += usage.get("cache_read_input_tokens", 0)
            except Exception:
                pass

grand_total = 0.0
for tier, u in totals.items():
    if sum(u.values()) == 0:
        continue
    p = PRICES[tier]
    cost = (u["in"]*p["in"] + u["out"]*p["out"] + u["cw"]*p["cw"] + u["cr"]*p["cr"]) / 1_000_000
    grand_total += cost
    print(f"{tier.capitalize():<8} | in: {u['in']:,} | cache_r: {u['cr']:,} | cache_w: {u['cw']:,} | out: {u['out']:,} | ${cost:.4f}")
print(f"Total Estimated API Cost: ${grand_total:.4f}")
