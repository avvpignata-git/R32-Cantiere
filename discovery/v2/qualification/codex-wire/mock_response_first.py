"""First response fixture: fixed data, no server or model started."""
import json

EXPECTED_TEXT = "R33: nota di prova ricevuta."


def render():
    usage = dict(input_tokens=0, input_tokens_details=None, output_tokens=0,
                 output_tokens_details=None, total_tokens=0)
    events = (
        dict(type="response.created", response=dict(id="fixture-response")),
        dict(type="response.output_item.done", item=dict(
            type="message", role="assistant", id="fixture-message",
            content=[dict(type="output_text", text=EXPECTED_TEXT)])),
        dict(type="response.completed", response=dict(id="fixture-response", usage=usage)),
    )
    return "".join(f"event: {event['type']}\ndata: {json.dumps(event, ensure_ascii=False)}\n\n"
                   for event in events)


if __name__ == "__main__":
    frames = render().split("\n\n")
    assert len(frames) == 4 and frames[-1] == ""
    events = [json.loads(frame.split("\ndata: ", 1)[1]) for frame in frames[:-1]]
    assert events[0]["response"]["id"] == events[2]["response"]["id"]
    assert events[1]["item"]["content"] == [{"type": "output_text", "text": EXPECTED_TEXT}]
    print("Three matched events; fixed text only; no server or credential.")
