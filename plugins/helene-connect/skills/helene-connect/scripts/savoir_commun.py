#!/usr/bin/env python3
"""Exchange only locally reviewed generic procedures; never anonymize case data.

One JSON request on stdin, one JSON result on stdout. No network, subprocess,
runtime execution, or writes. The sole read is the fixed sibling catalogue.
Producer/recipient labels are declared product identifiers, not authentication.
"""

from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path
import sys

REQUEST_SCHEMA = "supra-knowhow-transfer-request/v1"
CAPSULE_SCHEMA = "supra-knowhow-transfer/v1"
RESULT_SCHEMA = "supra-knowhow-transfer-result/v1"
CATALOGUE_VERSION = "1.0.0"
CATALOGUE_SHA256 = "20d6dd20eddd4b5fce37f1eb2ac7a827ba4bf03d838cbaaa1821030f295811a7"
PRODUCTS = frozenset({"supra-one", "jaime", "helene", "helene-portable"})
MAX_BYTES = 65536
MAX_METHODS = 8
MAX_DEPTH = 16
MAX_NODES = 4096
CATALOGUE_PATH = Path(__file__).resolve().parent.parent / "references" / "SAVOIR_COMMUN.json"


class Rejected(ValueError):
    """A stable, non-echoing error; never include supplied content."""

    def __init__(self, code: str):
        self.code = code
        super().__init__(code)


def _object(pairs):
    value = {}
    for key, item in pairs:
        if key in value:
            raise Rejected("DUPLICATE_JSON_KEY")
        value[key] = item
    return value


def _nonfinite(_value):
    raise Rejected("NONFINITE_JSON_NUMBER")


def validate_tree(value):
    pending, nodes = [(value, 0)], 0
    while pending:
        item, depth = pending.pop()
        nodes += 1
        if nodes > MAX_NODES:
            raise Rejected("JSON_TOO_MANY_VALUES")
        if depth > MAX_DEPTH:
            raise Rejected("JSON_TOO_DEEP")
        if type(item) is dict:
            if any(type(key) is not str for key in item):
                raise Rejected("INVALID_JSON_VALUE")
            pending.extend((child, depth + 1) for child in item.values())
        elif type(item) is list:
            pending.extend((child, depth + 1) for child in item)
        elif type(item) is float:
            if not math.isfinite(item):
                raise Rejected("NONFINITE_JSON_NUMBER")
        elif item is not None and type(item) not in (str, int, bool):
            raise Rejected("INVALID_JSON_VALUE")


def parse_json(raw: bytes):
    if type(raw) is not bytes or len(raw) > MAX_BYTES:
        raise Rejected("INPUT_TOO_LARGE")
    try:
        value = json.loads(raw.decode("utf-8"), object_pairs_hook=_object,
                           parse_constant=_nonfinite)
        validate_tree(value)
        return value
    except Rejected:
        raise
    except (UnicodeError, ValueError, RecursionError):
        raise Rejected("INVALID_JSON") from None


def canonical(value) -> bytes:
    validate_tree(value)
    try:
        return json.dumps(value, ensure_ascii=False, allow_nan=False,
                          sort_keys=True, separators=(",", ":")).encode("utf-8")
    except (TypeError, ValueError, UnicodeError, RecursionError):
        raise Rejected("INVALID_JSON_VALUE") from None


def digest(value) -> str:
    return hashlib.sha256(canonical(value)).hexdigest()


def exact_fields(value, fields, code="UNEXPECTED_FIELDS"):
    if type(value) is not dict or set(value) != set(fields):
        raise Rejected(code)


def product(value):
    if type(value) is not str or value not in PRODUCTS:
        raise Rejected("UNKNOWN_PRODUCT")
    return value


def load_catalogue():
    try:
        with CATALOGUE_PATH.open("rb") as handle:
            raw = handle.read(MAX_BYTES + 1)
    except OSError:
        raise Rejected("LOCAL_CATALOGUE_UNAVAILABLE") from None
    catalogue = parse_json(raw)
    if digest(catalogue) != CATALOGUE_SHA256:
        raise Rejected("LOCAL_CATALOGUE_NOT_PINNED")
    return catalogue


def method_ids(value, catalogue):
    known = {method["id"] for method in catalogue["methods"]}
    if type(value) is not list or not 1 <= len(value) <= MAX_METHODS:
        raise Rejected("INVALID_METHOD_SELECTION")
    if any(type(item) is not str or item not in known for item in value):
        raise Rejected("UNKNOWN_METHOD")
    if len(set(value)) != len(value):
        raise Rejected("DUPLICATE_METHOD")
    return sorted(value)


def compose_methods(value, catalogue):
    """Include the selected procedures' known dependencies, once each."""
    selected = method_ids(value, catalogue)
    by_id = {method["id"]: method for method in catalogue["methods"]}
    resolved, active = set(), set()

    def visit(method_id):
        if method_id in active:
            raise Rejected("LOCAL_CATALOGUE_DEPENDENCY_CYCLE")
        if method_id in resolved:
            return
        if method_id not in by_id:
            raise Rejected("LOCAL_CATALOGUE_DEPENDENCY_MISSING")
        active.add(method_id)
        for dependency in by_id[method_id]["dependencies"]:
            visit(dependency)
        active.remove(method_id)
        resolved.add(method_id)

    for item in selected:
        visit(item)
    if len(resolved) > MAX_METHODS:
        raise Rejected("INVALID_METHOD_SELECTION")
    return sorted(resolved)


def _base_capsule(source, target, ids, catalogue):
    source, target = product(source), product(target)
    if source == target:
        raise Rejected("SAME_PRODUCT")
    selected = compose_methods(ids, catalogue)
    by_id = {method["id"]: method for method in catalogue["methods"]}
    return {
        "schema": CAPSULE_SCHEMA,
        "catalogueVersion": CATALOGUE_VERSION,
        "catalogueSha256": CATALOGUE_SHA256,
        "source": source,
        "target": target,
        "methodIds": selected,
        "methods": [by_id[item] for item in selected],
        "classification": "generic_procedures_only",
        "status": "CANDIDATE",
        "identityAssurance": "declared_products_not_authenticated",
        "adopted": False,
        "authorityGranted": False,
        "externalActionsExecuted": False,
        "persisted": False,
    }


def _export(source, target, ids, catalogue):
    body = _base_capsule(source, target, ids, catalogue)
    return {**body, "capsuleSha256": digest(body)}


def _inspect(capsule, target, catalogue):
    product(target)
    fields = {"schema", "catalogueVersion", "catalogueSha256", "source",
              "target", "methodIds", "methods", "classification", "status",
              "identityAssurance", "adopted", "authorityGranted",
              "externalActionsExecuted", "persisted", "capsuleSha256"}
    exact_fields(capsule, fields, "INVALID_CAPSULE_FIELDS")
    if capsule["target"] != target:
        raise Rejected("WRONG_RECIPIENT")
    if capsule["catalogueVersion"] != CATALOGUE_VERSION:
        raise Rejected("CATALOGUE_VERSION_MISMATCH")
    if capsule["catalogueSha256"] != CATALOGUE_SHA256:
        raise Rejected("CATALOGUE_HASH_MISMATCH")
    expected = _export(capsule["source"], target, capsule["methodIds"], catalogue)
    # Compare canonical typed values, not Python equality (False == 0).
    # The supplied digest never overrides the locally pinned method contents.
    if canonical(capsule) != canonical(expected):
        raise Rejected("CAPSULE_NOT_LOCAL_PROJECTION")
    return expected


def handle(request):
    validate_tree(request)
    if type(request) is not dict:
        raise Rejected("INVALID_REQUEST")
    operation = request.get("operation")
    if operation == "export":
        exact_fields(request, {"schema", "operation", "source", "target", "methodIds"})
    elif operation == "inspect":
        exact_fields(request, {"schema", "operation", "target", "capsule"})
    else:
        raise Rejected("UNKNOWN_OPERATION")
    if request["schema"] != REQUEST_SCHEMA:
        raise Rejected("REQUEST_SCHEMA_MISMATCH")
    catalogue = load_catalogue()
    if operation == "export":
        capsule = _export(request["source"], request["target"], request["methodIds"], catalogue)
        status = "CANDIDATE"
    else:
        capsule = _inspect(request["capsule"], request["target"], catalogue)
        status = "REVIEW_REQUIRED"
    return {
        "schema": RESULT_SCHEMA,
        "operation": operation,
        "status": status,
        "catalogueVerified": True,
        "capsule": capsule,
        "identityAuthenticated": False,
        "adopted": False,
        "authorityGranted": False,
        "externalActionsExecuted": False,
        "persisted": False,
        "limits": [
            "Only locally reviewed generic procedures are accepted; no case text is anonymized.",
            "Product labels are declared, not authenticated; no cross-account transport is performed.",
            "Reception requires the recipient's applicability review; no adoption or execution is granted.",
            "Unknown or changed methods require a separately reviewed catalogue release.",
        ],
    }


def main():
    try:
        if len(sys.argv) != 1:
            raise Rejected("CLI_ARGUMENTS_NOT_SUPPORTED")
        result = handle(parse_json(sys.stdin.buffer.read(MAX_BYTES + 1)))
        code = 0
    except Rejected as error:
        result = {"schema": RESULT_SCHEMA, "status": "REJECTED",
                  "error": {"code": error.code}, "adopted": False,
                  "authorityGranted": False, "externalActionsExecuted": False,
                  "persisted": False}
        code = 2
    sys.stdout.write(canonical(result).decode("utf-8") + "\n")
    return code


if __name__ == "__main__":
    raise SystemExit(main())
