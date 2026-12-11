"""Start one runnable journey from retrieval to a readable search brief."""
import unittest
from hashlib import sha256

from research_coverage import load_fixture, run_trial
from research_screening import SearchBatch, Screening, candidate_view, make_screened_brief, view_id
from research_screening_example import inputs
from source_anchor import Anchor, Snapshot


class ResearchWalkthroughTests(unittest.TestCase):
    def test_expanded_search_emits_brief_but_retains_explicit_open_gap(self):
        corpus = load_fixture()
        results = run_trial(corpus)["decorrenza"]["expanded"][None]
        f = inputs()
        p = f["state"].project
        hits = tuple(results["found"])
        local = {k: f[k] for k in ("records", "associations", "allowed", "snapshots")}
        local["associations"][(p, f["state"].active)] = hits
        for rid in hits:
            raw = corpus["documents"][rid].encode()
            local["allowed"][(p, rid)] = Anchor(p, rid, "v1", sha256(raw).hexdigest(), 0, len(raw))
            local["snapshots"][(p, rid)] = Snapshot(p, rid, "v1", "utf8-file", raw)
        batch = SearchBatch(f["scope"], f["question"], "espansa", hits, results["truncated"])
        view, _ = candidate_view(f["state"], batch, **local)
        positions = {
            "a-regola": ("a-favore", None), "a-sinonimo": ("a-favore", None),
            "a-negativa": ("contrari", None), "a-estraneo": ("non-pertinente", "Aggiornamento software."),
            "a-vicino": ("non-pertinente", "Comunicazione sulle ferie."),
        }
        packet, status = make_screened_brief(
            f["state"], f["scope"], f["question"], batch, Screening(view_id(view), positions),
            ("Verificare eventuali attestazioni formulate con altre parole.",), budget=8192, **local)
        self.assertEqual(status, "scheda-pronta")
        self.assertEqual(packet["esame-campione"]["fuori-dalla-lista"], 0)
        self.assertEqual(packet["contrari"][0]["riferimento"], "a-negativa")
        self.assertTrue(packet["lacune"])
        self.assertEqual(results["missed_adverse"], ["a-parafrasi"])
