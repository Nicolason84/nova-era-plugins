#!/usr/bin/env python3
"""Select possible host routes from closed, caller-reported capability states.

This module performs no discovery, probing, model call, file access, persistence,
or external action. Its output is a plan, never proof that a host supports it.
The optional CLI accepts one bounded JSON object on stdin and writes one result.
"""

from __future__ import annotations

import json
import sys

REQUEST_SCHEMA = "supra-host-route-request/v1"
RESULT_SCHEMA = "supra-host-route-result/v1"
MAX_BYTES = 8192
CAPABILITIES = frozenset({
    "nativeContext", "calculation", "mcpApps", "artifacts", "fileOutput",
    "save", "schedule",
})
STATES = frozenset({"supported", "unsupported", "unknown"})
OUTPUTS = frozenset({"text", "interactive", "file"})


class Rejected(ValueError):
    """Stable rejection without reflecting supplied content."""

    def __init__(self, code):
        self.code = code
        super().__init__(code)


def _object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise Rejected("DUPLICATE_JSON_KEY")
        result[key] = value
    return result


def _nonfinite(_value):
    raise Rejected("INVALID_JSON")


def parse_json(raw):
    if type(raw) is not bytes or len(raw) > MAX_BYTES:
        raise Rejected("INPUT_TOO_LARGE")
    try:
        return json.loads(raw.decode("utf-8"), object_pairs_hook=_object,
                          parse_constant=_nonfinite)
    except Rejected:
        raise
    except (UnicodeError, ValueError, RecursionError):
        raise Rejected("INVALID_JSON") from None


def select_routes(request):
    """Return a non-executing plan; supplied states remain unverified claims."""
    if type(request) is not dict:
        raise Rejected("INVALID_REQUEST")
    required = {"schema", "preferredOutput"}
    optional = {"capabilities", "needsCalculation", "saveRequested", "followupRequested"}
    if not required <= request.keys() or set(request) - required - optional:
        raise Rejected("INVALID_FIELDS")
    if request["schema"] != REQUEST_SCHEMA:
        raise Rejected("SCHEMA_MISMATCH")
    preferred = request["preferredOutput"]
    if type(preferred) is not str or preferred not in OUTPUTS:
        raise Rejected("INVALID_OUTPUT")
    for field in ("needsCalculation", "saveRequested", "followupRequested"):
        if field in request and type(request[field]) is not bool:
            raise Rejected("INVALID_FLAG")
    supplied = request.get("capabilities", {})
    if type(supplied) is not dict or set(supplied) - CAPABILITIES:
        raise Rejected("INVALID_CAPABILITIES")
    if any(type(value) is not str or value not in STATES for value in supplied.values()):
        raise Rejected("INVALID_CAPABILITY_STATE")
    states = {key: supplied.get(key, "unknown") for key in sorted(CAPABILITIES)}

    choices = {
        "interactive": [("mcpApps", "mcp_app"), ("artifacts", "artifact"),
                        ("fileOutput", "static_file")],
        "file": [("fileOutput", "static_file")],
        "text": [],
    }
    presentation, blocked = "text", []
    for capability, route in choices[preferred]:
        if states[capability] == "supported":
            presentation = route
            break
        blocked.append({"capability": capability, "reportedState": states[capability]})

    computation = "not_requested"
    if request.get("needsCalculation", False):
        computation = ("host_calculator" if states["calculation"] == "supported"
                       else "formula_only_not_calculated")
    saving = "not_requested"
    if request.get("saveRequested", False):
        saving = ("use_existing_authorized_host_save" if states["save"] == "supported"
                  else "return_result_without_claiming_saved")
    followup = "not_requested"
    if request.get("followupRequested", False):
        followup = ("use_existing_authorized_host_scheduler" if states["schedule"] == "supported"
                    else "manual_next_step_no_automation")

    return {
        "schema": RESULT_SCHEMA,
        "status": "PLAN_ONLY",
        "capabilityEvidence": "caller_reported_unverified_by_module",
        "reportedStates": states,
        "discoveryPerformed": False,
        "authorizationChecked": False,
        "authorityGranted": False,
        "externalActionsExecuted": False,
        "persisted": False,
        "context": {"route": "use_authorized_native_context"
                    if states["nativeContext"] == "supported" else "current_conversation_only",
                    "privateSync": False},
        "computation": {"route": computation, "executionProved": False},
        "presentation": {"requested": preferred, "route": presentation,
                         "fallbackReasons": blocked, "renderingProved": False},
        "save": {"route": saving, "persisted": False},
        "followup": {"route": followup, "scheduled": False},
        "nextCheck": "verify_live_tool_and_existing_scope_before_execution",
    }


def main():
    try:
        if len(sys.argv) != 1:
            raise Rejected("CLI_ARGUMENTS_NOT_SUPPORTED")
        result = select_routes(parse_json(sys.stdin.buffer.read(MAX_BYTES + 1)))
        code = 0
    except Rejected as error:
        result = {"schema": RESULT_SCHEMA, "status": "REJECTED",
                  "error": {"code": error.code}, "discoveryPerformed": False,
                  "authorityGranted": False, "externalActionsExecuted": False,
                  "persisted": False}
        code = 2
    sys.stdout.write(json.dumps(result, ensure_ascii=False, allow_nan=False,
                               sort_keys=True, separators=(",", ":")) + "\n")
    return code


if __name__ == "__main__":
    raise SystemExit(main())
