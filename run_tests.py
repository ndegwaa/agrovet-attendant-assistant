"""Runs scenarios.json and writes results/transcripts.md for you to annotate by hand."""
import json, os, datetime
from agrovet import ask, render, MODEL

os.makedirs("results", exist_ok=True)
scen = json.load(open("scenarios.json", encoding="utf-8"))
md = [f"# Test run {datetime.datetime.now():%Y-%m-%d %H:%M} | model: {MODEL}\n"]
for s in scen:
    hist = []
    md.append(f"\n## {s['id']}. {s['title']}\n**What I expected:** {s['why']}\n")
    for t in s["turns"]:
        d, f = ask(hist, t)
        md.append(f"**Attendant:** {t}\n\n```\n{render(d, f)}\n```\n")
    md.append("**Did well:** _fill in_\n\n**Failed:** _fill in_\n\n**What I'd change:** _fill in_\n\n---")
    print("done", s["id"])
open("results/transcripts.md", "w", encoding="utf-8").write("\n".join(md))
print("Wrote results/transcripts.md")
