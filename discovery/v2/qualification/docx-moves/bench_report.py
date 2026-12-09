"""Verify balance and report timings without pretending this is a production SLO."""
import collections,json,statistics,sys
e=json.load(open(sys.argv[1])); rows=e["raw"]
names={"baseline","parent","fork","port"}
rounds=collections.defaultdict(dict)
positions=collections.defaultdict(collections.Counter)
worst={}
for r in rows:
    a=r["variant"]; i=r["round"]; pos=r["position"]
    assert a in names and a not in rounds[i] and r["operations"]==500 and r["ns"]>0
    rounds[i][a]=r["ns"]/r["operations"]/1e6
    positions[a][pos]+=1
assert set(positions)==names and set(rounds)==set(range(8))
assert all(set(x)==names for x in rounds.values())
assert all(x=={0:2,1:2,2:2,3:2} for x in positions.values())
for variant in ["baseline","parent","fork","port"]:
    v=[x[variant] for x in rounds.values()]
    m=statistics.median(v)
    assert abs(m-e["median_ms"][variant])<1e-10
    print(f"{variant}: {m:.3f} ms  [{min(v):.3f}, {max(v):.3f}]")
for a,b in (("fork","parent"),("port","baseline")):
    p=[100*(x[a]/x[b]-1) for x in rounds.values()]
    print(f"{a}/{b}: paired median {statistics.median(p):+.1f}%  [{min(p):+.1f}%, {max(p):+.1f}%]")
