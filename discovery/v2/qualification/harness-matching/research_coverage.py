"""Measure misses and noise on a fixed, hand-labelled public synthetic fixture."""
from contextlib import closing
import json
from pathlib import Path
import sqlite3

FIXTURE = Path(__file__).with_name("research_coverage_fixture.json")


def load_fixture():
    return json.loads(FIXTURE.read_text(encoding="utf-8"))


def run_trial(fixture, caps=(2, 4, None)):
    """Queries come only from the fixed fixture, never from a model or network."""
    output = {}
    with closing(sqlite3.connect(":memory:")) as db:
        db.execute("CREATE VIRTUAL TABLE trial USING fts5(id UNINDEXED, text)")
        db.executemany("INSERT INTO trial VALUES (?, ?)", fixture["documents"].items())
        for topic, spec in sorted(fixture["topics"].items()):
            gold = spec["gold"]
            output[topic] = {}
            for strategy in ("baseline", "expanded"):
                terms = spec[strategy]
                query = " OR ".join('"' + term.replace('"', '""') + '"' for term in terms)
                ranked = [r[0] for r in db.execute(
                    "SELECT id FROM trial WHERE trial MATCH ? ORDER BY bm25(trial), id", (query,))]
                output[topic][strategy] = {}
                for cap in caps:
                    visible = ranked[:cap]
                    missed = sorted(set(gold) - set(visible))
                    output[topic][strategy][cap] = {
                        "found": visible,
                        "missed": missed,
                        "missed_adverse": [key for key in missed if gold[key] == "contrario"],
                        "noise": [key for key in visible if key not in gold],
                        "truncated": len(ranked) - len(visible),
                    }
    return output


if __name__ == "__main__":
    result = run_trial(load_fixture())
    print(f"SQLite {sqlite3.sqlite_version}. I soli riscontri attesi sono quelli della fixture.")
    for topic, strategies in result.items():
        for strategy, limits in strategies.items():
            for cap, r in limits.items():
                print(f"{topic:11} {strategy:8} {str(cap or 'tutti'):5} "
                      f"pertinenti={len(r['found'])-len(r['noise'])} "
                      f"omessi={len(r['missed'])} contrari_omessi={len(r['missed_adverse'])} "
                      f"rumore={len(r['noise'])} tagliati={r['truncated']}")
