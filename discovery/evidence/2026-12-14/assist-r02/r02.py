"""R02: one scheduler, four independent simulated roles. No models or judge inputs."""
import asyncio
import hashlib
import json
from pathlib import Path
import statistics
import time

CASE_ID = "R02"
ROLES = ("esecutore", "case_assistant", "skill_assistant", "compliance_sentinel")
SCOPE = ("SYN-01", 1)
D = "skill_assistant"
ONLY_REQUEST = "Correggi “12” in “13” soltanto nella motivazione. Lascia intatte le conclusioni."


def digest(data):
    return hashlib.sha256(data).hexdigest()


def load(cases_path, roles_path):
    cases = json.loads(cases_path.read_bytes())
    spec = json.loads(roles_path.read_bytes())
    matches = [row for row in cases if row.get("id") == CASE_ID]
    if (len(matches) != 1 or tuple(spec.get("roles", ())) != ROLES or
            spec.get("payload") != "request" or spec.get("trial_delay_role") != D or
            spec.get("test_context") != "synthetic"):
        raise ValueError("unexpected fixture")
    case = matches[0]
    if (case["practice"], case["revision"], case["request"]) != (*SCOPE, ONLY_REQUEST):
        raise ValueError("unexpected case or instructions")
    return case


async def run(case):
    request = case["request"].encode("utf-8")
    # Shared request bytes only. Each actor has its own mailbox and no peer result.
    mailboxes = {role: asyncio.Queue(maxsize=1) for role in ROLES}
    started = {role: asyncio.Event() for role in ROLES}
    release = asyncio.Event()
    outputs = {}
    received = {}
    trace = []
    t0 = time.perf_counter_ns()

    async def worker(role):
        own_bytes = await mailboxes[role].get()
        received[role] = own_bytes
        trace.append((role, "start", time.perf_counter_ns()-t0))
        started[role].set()
        await asyncio.sleep(0)  # Yield after start; no actor waits for another actor output.
        if role == D:
            await release.wait()
        if own_bytes != request:
            raise ValueError("request altered")
        # Hard-coded behavior of the R02 lab, not a general adjudicator.
        if role == "esecutore":
            motivation = case["base"]
            if motivation.count("12") != 1:
                raise ValueError("unexpected base")
            outputs[role] = {"motivazione": motivation.replace("12", "13", 1),
                             "conclusioni": case["protected_text"], "mode": "proposal-only"}
        elif role == "case_assistant":
            outputs[role] = {"practice": case["practice"], "revision": case["revision"]}
        elif role == "skill_assistant":
            outputs[role] = {"instruction": "Modifica la sola motivazione."}
        else:
            outputs[role] = {"protected_sha256": digest(case["protected_text"].encode("utf-8")),
                             "checks": "conclusioni da mantenere letteralmente"}
        trace.append((role, "done", time.perf_counter_ns()-t0))

    for box in mailboxes.values():
        box.put_nowait(request)
    tasks = {role: asyncio.create_task(worker(role)) for role in ROLES}
    try:
        await asyncio.gather(*(started[role].wait() for role in ROLES))
        await tasks["esecutore"]
        finished_before_release = list(outputs)
        if D in finished_before_release:
            raise ValueError("delay did not hold")
        release.set()
        await asyncio.gather(*tasks.values())
    finally:
        for task in tasks.values():
            if not task.done():
                task.cancel()
        await asyncio.gather(*tasks.values(), return_exceptions=True)

    draft = outputs["esecutore"]
    if (draft["motivazione"] != case["proposal"] or
            draft["conclusioni"].encode("utf-8") != case["closing"].encode("utf-8") or
            draft["conclusioni"].encode("utf-8") != case["protected_text"].encode("utf-8")):
        raise ValueError("protected section or requested edit mismatch")
    if set(received) != set(ROLES) or any(row != request for row in received.values()):
        raise ValueError("requests differed")
    return {"case": CASE_ID, "practice": case["practice"], "revision": case["revision"],
            "request_bytes": len(request), "request_sha256": {k:digest(v) for k,v in received.items()},
            "finished_before_release": finished_before_release, "actor_trace": trace,
            "elapsed_ns": time.perf_counter_ns()-t0, "outputs": outputs,
            "external_effects": 0, "model_calls": 0}


async def main(case):
    out = await run(case)
    out.pop("elapsed_ns")
    print(json.dumps(out, ensure_ascii=False))
    for n in (100, 200, 500):
        rows = [await run(case) for _ in range(n)]
        print(json.dumps({"interactions":n, "actors":4*n,
            "p50_ns":round(statistics.median(r["elapsed_ns"] for r in rows)),
            "sezione_protetta_coerente":n, "model_calls":0,"external_effects":0}))


if __name__ == "__main__":
    import sys
    asyncio.run(main(load(Path(sys.argv[1]), Path(sys.argv[2]))))
