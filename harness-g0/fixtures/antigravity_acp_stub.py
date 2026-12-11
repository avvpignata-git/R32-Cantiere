#!/usr/bin/python3
import json
import sys
for line in sys.stdin:
    call = json.loads(line)
    response = {"jsonrpc": "2.0", "id": call["id"]}
    if call["method"] == "initialize":
        response["result"] = {"protocolVersion": 1, "agentInfo": {"version": "synthetic"}, "authMethods": [{"id": "oauth-personal"}]}
    elif call["method"] == "session/new":
        assert call["params"] == {"cwd": "/tmp/project", "mcpServers": []}
        response["error"] = {"code": -32000, "message": "Authentication required"}
    else:
        sys.exit(1)
    print(json.dumps(response), flush=True)
