from pathlib import Path
from types import SimpleNamespace
import importlib.util
import sys
import unittest

p = Path(sys.argv.pop(1))
spec = importlib.util.spec_from_file_location("candidate",p)
c = importlib.util.module_from_spec(spec)
spec.loader.exec_module(c)

def msg(role, content):
    return {"role":role,"content":content}

def agent():
    a = SimpleNamespace(items=[msg("user","first")],cfg={"model":"m1"},provider=SimpleNamespace(name="p"),
                        prompt="fixed",tools=[],meta={})
    a.meta["compaction_usage"] = {**c.usage_checkpoint(a),"tokens":12345}
    return a

class Qualification(unittest.TestCase):
    def test_append_extends_previous_count_only_as_estimate(self):
        a=agent()
        a.items.append(msg("user","other"))
        self.assertEqual(c.context_tokens(a),12345+c.estimate(a.items[-1]))
    def test_edit_invalidates_prefix_count(self):
        a=agent()
        a.items[0]["content"]="changed"
        self.assertLess(c.context_tokens(a),12345)
    def test_switch_invalidates_count(self):
        for key in ["model","provider","prompt"]:
            a=agent()
            if key=="model": a.cfg[key]="m2"
            elif key=="provider": a.provider.name="p2"
            else: a.prompt="new"
            self.assertLess(c.context_tokens(a),12345,key)
    def test_tool_change_invalidates_count(self):
        a=agent()
        a.tools.append({"name":"reader"})
        self.assertLess(c.context_tokens(a),12345)
    def test_missing_result_refuses_compaction(self):
        items=[msg("user","old"),msg("assistant","old reply"),msg("user","new"),
               {"type":"function_call","call_id":"c1","name":"read"}]
        self.assertIsNone(c.prepare(items,1))
    def test_last_mediated_read_pair_retained(self):
        pair=[{"type":"function_call","call_id":"c2","name":"read"},
              {"type":"function_call_output","call_id":"c2","output":"z"*3000}]
        items=[msg("user","old"),msg("assistant","reply"),msg("user","new"),*pair]
        self.assertEqual(c.prepare(items,1)["kept"][-2:],pair)
    def test_overflow_is_not_throttling(self):
        self.assertTrue(c.overflow(SimpleNamespace(status=413)))
        self.assertFalse(c.overflow(SimpleNamespace(status=413,body="rate limit")))
    def test_summary_input_can_drop_a_decisive_qualification(self):
        items=[{"type":"function_call_output","call_id":"c1",
                "output":"z"*2001+" NOT APPROVED"}]
        rendered=c.serialize(items,SimpleNamespace(name="openai-responses"))
        self.assertNotIn("NOT APPROVED",rendered)
        self.assertIn("truncated",rendered)

unittest.main()
