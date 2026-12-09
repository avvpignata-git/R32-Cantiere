"""Regression assertions for the verified three-pin differential, not a generic Word validator."""
import json,sys
report=json.load(open(sys.argv[1]))["variants"]
moves={"moveFrom":1,"moveTo":1}
split={"del":1,"ins":1}

def revisions(counts):return [{k:v for k,v in s.items() if k != "plain"} for s in counts]
def names(story,side):return {name for _,name in story.get("move"+side+"RangeStart",[])}
expected={
 "baseline":{"body":[split],"textbox":[{},split],"parallel":[split,split]},
 "parent":{"body":[moves],"textbox":[{},split],"parallel":[moves,split]},
 "fork":{"body":[moves],"textbox":[{},moves],"parallel":[moves,moves]}
}
for variant,cases in report.items():
    expected[variant]["cross_unmarked"]=[{"del":1},{"ins":1}]
    expected[variant]["cross_named"]=[{"moveFrom":1},{"moveTo":1}]
    for case,observations in cases.items():
        assert len(observations)==2,(variant,case)
        for out in observations:
            assert revisions(out["counts"])==expected[variant][case],(variant,case,out)
            for k in ("text_and_metadata_preserved","final_text_by_story_preserved","choice_and_fallback_same_text_revisions","range_ids_close_in_each_story"):
                assert out[k],(variant,case,k)
            if case=="cross_named":
                assert names(out["xml"][0],"From")==names(out["xml"][1],"To")=={"CrossExplicit"}
            else:
                assert out["range_names_pair_in_each_story"],(variant,case)
            if variant=="fork" and case=="parallel":
                a,b=(names(story,"From") for story in out["xml"])
                assert len(a)==len(b)==1 and a.isdisjoint(b),(variant,case,out)
print("30 verified OOXML observations (3 revisions x 5 fixtures x 2 saves)")
