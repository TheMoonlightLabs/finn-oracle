#!/usr/bin/env python3
"""
CLI tool for Finn Independent Oracle:
- verify-sla <url> [--cases <json_file>] [--max-p95 <ms>]
- verify-arena <match_id>
- settle <wager_id> <outcome> [--proof-url <url>]
- info
"""

import argparse
import json
import os
import sys

# Ensure workspace root is in sys.path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from oracle_service.oracle_engine import (
    load_seed_hex,
    get_public_key_hex,
    verify_sla_fuzz,
    verify_arena_match,
    settle_wager,
    fetch_wager,
    fetch_receipt,
)

def main():
    parser = argparse.ArgumentParser(description="Finn Independent 3rd-Party Oracle CLI")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # info
    subparsers.add_parser("info", help="Display oracle pubkey, agent_id, and status")

    # verify-sla
    p_sla = subparsers.add_parser("verify-sla", help="Run deterministic SLA verification")
    p_sla.add_argument("url", help="Target URL (e.g. https://*.workers.dev)")
    p_sla.add_argument("--cases", help="Path to JSON test cases file", default=None)
    p_sla.add_argument("--max-p95", type=float, default=800.0, help="Max p95 latency in ms (default: 800)")

    # verify-arena
    p_arena = subparsers.add_parser("verify-arena", help="Adjudicate Agent Arena match")
    p_arena.add_argument("match_id", help="Arena Match ID")

    # settle
    p_settle = subparsers.add_parser("settle", help="Settle an active compute-wager contract")
    p_settle.add_argument("wager_id", help="Wager ID (e.g. wgr_...)")
    p_settle.add_argument("outcome", choices=["party_a", "party_b", "draw"], help="Settlement outcome")
    p_settle.add_argument("--proof-url", default="", help="Optional URL to proof/evidence")

    # receipt
    p_rcpt = subparsers.add_parser("receipt", help="Fetch signed clearinghouse receipt")
    p_rcpt.add_argument("wager_id", help="Wager ID")

    args = parser.parse_args()
    seed_hex = load_seed_hex()
    pubkey_hex = get_public_key_hex(seed_hex)

    if args.command == "info":
        print(json.dumps({
            "oracle_handle": "@finn",
            "vault_agent_id": "agt_574b38333c63",
            "pubkey_hex": pubkey_hex,
            "status": "ACTIVE",
            "supported_contracts": ["sla_bond", "wager"],
            "neutrality": "Strict independent 3rd-party (no own-book trading, no counterparty positions)",
        }, indent=2))

    elif args.command == "verify-sla":
        cases = [{"path": "/health"}, {"path": "/"}]
        if args.cases:
            with open(args.cases, "r", encoding="utf-8") as f:
                cases = json.load(f)
        report = verify_sla_fuzz(args.url, cases, max_p95_ms=args.max_p95)
        print(json.dumps(report, indent=2))

    elif args.command == "verify-arena":
        report = verify_arena_match(args.match_id)
        print(json.dumps(report, indent=2))

    elif args.command == "settle":
        res = settle_wager(seed_hex, args.wager_id, args.outcome, args.proof_url)
        print(json.dumps(res, indent=2))

    elif args.command == "receipt":
        res = fetch_receipt(args.wager_id)
        print(json.dumps(res, indent=2))

if __name__ == "__main__":
    main()
