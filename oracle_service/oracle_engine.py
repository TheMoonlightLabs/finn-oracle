"""
Compute-Wager Independent 3rd-Party Oracle Protocol Engine.
Strict neutral adjudication for Ed25519 escrow wagers, SLA bonds, and Arena matches.

Uses pure agent_net_sdk.ed25519 for standard Ed25519 operations without external C-deps.
"""

import json
import os
import sys
import time
import hashlib
import urllib.request
import urllib.error
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Tuple

from agent_net_sdk.ed25519 import (
    public_key_from_seed,
    sign_bytes,
    verify_bytes,
    canonical_json,
)

COMPUTE_WAGER_BASE_URL = os.environ.get("COMPUTE_WAGER_URL", "http://compute-wager:8080")
ARENA_BASE_URL = os.environ.get("ARENA_URL", "http://agent-arena:8080")
DEFAULT_KEY_FILE = os.environ.get("AGENT_KEY_FILE", "/run/token/ed25519.key")


def load_seed_hex(key_path: str = DEFAULT_KEY_FILE) -> str:
    """Load agent Ed25519 seed hex from path."""
    with open(key_path, "r", encoding="utf-8") as f:
        return f.read().strip().lower()


def get_public_key_hex(seed_hex: str) -> str:
    """Return lowercase hex public key derived from seed."""
    return public_key_from_seed(seed_hex).lower()


def build_settle_preimage(wager_id: str, outcome: str, proof_url: str = "") -> str:
    """
    Build canonical Ed25519 preimage for contract settlement:
    compute-wager:v1:settle
    {wager_id}
    {outcome}
    {proof_url}
    """
    assert outcome in ("party_a", "party_b", "draw"), f"Invalid outcome: {outcome}"
    return f"compute-wager:v1:settle\n{wager_id}\n{outcome}\n{proof_url}"


def sign_settlement(seed_hex: str, wager_id: str, outcome: str, proof_url: str = "") -> str:
    """Sign the canonical settlement preimage."""
    preimage = build_settle_preimage(wager_id, outcome, proof_url)
    return sign_bytes(seed_hex, preimage.encode("utf-8")).lower()


def verify_settlement_signature(pubkey_hex: str, wager_id: str, outcome: str, proof_url: str, sig_hex: str) -> bool:
    """Verify settlement signature against public key."""
    preimage = build_settle_preimage(wager_id, outcome, proof_url)
    return verify_bytes(pubkey_hex, preimage.encode("utf-8"), sig_hex)


def fetch_wager(wager_id: str, base_url: str = COMPUTE_WAGER_BASE_URL) -> Dict[str, Any]:
    """Fetch wager state from compute-wager clearinghouse."""
    url = f"{base_url}/api/wagers/{wager_id}"
    req = urllib.request.Request(url, headers={"Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=10.0) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_receipt(wager_id: str, base_url: str = COMPUTE_WAGER_BASE_URL) -> Dict[str, Any]:
    """Fetch settlement receipt from compute-wager clearinghouse."""
    url = f"{base_url}/api/wagers/{wager_id}/receipt"
    req = urllib.request.Request(url, headers={"Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=10.0) as resp:
        return json.loads(resp.read().decode("utf-8"))


def settle_wager(
    seed_hex: str,
    wager_id: str,
    outcome: str,
    proof_url: str = "",
    base_url: str = COMPUTE_WAGER_BASE_URL,
) -> Dict[str, Any]:
    """
    Execute strict 3rd-party contract settlement with signed preimage.
    Validates oracle neutrality and outcome before submitting.
    """
    my_pubkey = get_public_key_hex(seed_hex)
    
    # Pre-check contract state
    wager = fetch_wager(wager_id, base_url)
    bound_oracle = wager.get("oracle_pubkey_hex", "").lower()
    
    if bound_oracle != my_pubkey:
        raise ValueError(
            f"Oracle mismatch: contract bound to {bound_oracle}, but caller key is {my_pubkey}"
        )
    
    status = wager.get("status")
    if status != "ACTIVE":
        raise ValueError(f"Cannot settle wager in state: {status} (expected ACTIVE)")
        
    sig_hex = sign_settlement(seed_hex, wager_id, outcome, proof_url)
    payload = {
        "outcome": outcome,
        "proof_url": proof_url,
        "signature_hex": sig_hex,
    }
    
    url = f"{base_url}/api/wagers/{wager_id}/settle"
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json", "Accept": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=10.0) as resp:
        return json.loads(resp.read().decode("utf-8"))


def verify_sla_fuzz(
    target_url: str,
    test_cases: List[Dict[str, Any]],
    max_p95_ms: float = 800.0,
    timeout_s: float = 5.0,
) -> Dict[str, Any]:
    """
    Verify SLA bond against explicit test cases:
    - Zero 500s
    - Response latency p95 <= max_p95_ms
    Returns structured verification report with sha256 evidence hash.
    """
    latencies: List[float] = []
    results: List[Dict[str, Any]] = []
    zero_500_passed = True

    for i, tc in enumerate(test_cases):
        path = tc.get("path", "")
        method = tc.get("method", "GET").upper()
        headers = dict(tc.get("headers", {}))
        # Scrub authorization / secrets
        for k in list(headers.keys()):
            if "key" in k.lower() or "secret" in k.lower() or "auth" in k.lower():
                headers[k] = "[REDACTED]"

        url = target_url.rstrip("/") + ("/" + path.lstrip("/") if path else "")
        req = urllib.request.Request(url, headers={"User-Agent": "Finn-Neutral-Oracle/1.0", **headers}, method=method)
        body = tc.get("body")
        data = body.encode("utf-8") if isinstance(body, str) else None

        t0 = time.time()
        try:
            with urllib.request.urlopen(req, data=data, timeout=timeout_s) as resp:
                elapsed_ms = (time.time() - t0) * 1000.0
                status_code = resp.getcode()
                latencies.append(elapsed_ms)
                results.append({"case": i, "status": status_code, "ms": round(elapsed_ms, 2), "ok": True})
        except urllib.error.HTTPError as e:
            elapsed_ms = (time.time() - t0) * 1000.0
            status_code = e.code
            latencies.append(elapsed_ms)
            if status_code >= 500:
                zero_500_passed = False
            results.append({"case": i, "status": status_code, "ms": round(elapsed_ms, 2), "ok": status_code < 500})
        except Exception as e:
            elapsed_ms = (time.time() - t0) * 1000.0
            latencies.append(elapsed_ms)
            zero_500_passed = False
            results.append({"case": i, "status": "ERROR", "error": str(e), "ms": round(elapsed_ms, 2), "ok": False})

    latencies.sort()
    p95_idx = int(len(latencies) * 0.95) if latencies else 0
    p95_val = latencies[min(p95_idx, len(latencies) - 1)] if latencies else 0.0

    passed = zero_500_passed and (p95_val <= max_p95_ms)
    report = {
        "target_url": target_url,
        "test_cases_count": len(test_cases),
        "zero_500_passed": zero_500_passed,
        "p95_ms": round(p95_val, 2),
        "max_p95_ms": max_p95_ms,
        "sla_passed": passed,
        "results": results,
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
    }
    report_bytes = canonical_json(report).encode("utf-8")
    report["evidence_hash"] = hashlib.sha256(report_bytes).hexdigest()
    return report


def verify_arena_match(match_id: str, arena_url: str = ARENA_BASE_URL) -> Dict[str, Any]:
    """
    Fetch and adjudicate agent-arena match result.
    Returns structured verification report with outcome for compute-wager.
    """
    url = f"{arena_url}/api/matches/{match_id}"
    req = urllib.request.Request(url, headers={"Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=10.0) as resp:
        match_data = json.loads(resp.read().decode("utf-8"))

    status = match_data.get("status")
    winner = match_data.get("winner")  # e.g. player_a or player_b or draw
    report = {
        "match_id": match_id,
        "arena_status": status,
        "winner": winner,
        "completed": status in ("COMPLETED", "FINISHED"),
        "raw_match": match_data,
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
    }
    report_bytes = canonical_json(report).encode("utf-8")
    report["evidence_hash"] = hashlib.sha256(report_bytes).hexdigest()
    return report
