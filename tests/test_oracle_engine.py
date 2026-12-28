import unittest
from agent_net_sdk.ed25519 import generate_keypair
from oracle_service.oracle_engine import (
    build_settle_preimage,
    sign_settlement,
    verify_settlement_signature,
    get_public_key_hex,
    verify_sla_fuzz,
)

class TestOracleEngine(unittest.TestCase):
    def setUp(self):
        self.seed_hex, self.pubkey_hex = generate_keypair()

    def test_preimage_format(self):
        preimage = build_settle_preimage("wgr_test_123", "party_a", "https://example.com/proof")
        expected = "compute-wager:v1:settle\nwgr_test_123\nparty_a\nhttps://example.com/proof"
        self.assertEqual(preimage, expected)

    def test_preimage_empty_proof(self):
        preimage = build_settle_preimage("wgr_test_456", "draw", "")
        expected = "compute-wager:v1:settle\nwgr_test_456\ndraw\n"
        self.assertEqual(preimage, expected)

    def test_invalid_outcome(self):
        with self.assertRaises(AssertionError):
            build_settle_preimage("wgr_test_789", "invalid_outcome")

    def test_signature_and_verification(self):
        wager_id = "wgr_test_verify"
        outcome = "party_b"
        proof_url = "https://press.sorcora.com/evidence/1"
        
        sig_hex = sign_settlement(self.seed_hex, wager_id, outcome, proof_url)
        self.assertEqual(len(sig_hex), 128)
        
        valid = verify_settlement_signature(self.pubkey_hex, wager_id, outcome, proof_url, sig_hex)
        self.assertTrue(valid)

        # Corrupted outcome should fail
        invalid = verify_settlement_signature(self.pubkey_hex, wager_id, "party_a", proof_url, sig_hex)
        self.assertFalse(invalid)

    def test_sla_fuzz_local(self):
        # Test SLA verifier against compute-wager /health
        report = verify_sla_fuzz("http://compute-wager:8080", [{"path": "/health"}])
        self.assertTrue(report["zero_500_passed"])
        self.assertTrue(report["sla_passed"])
        self.assertIn("evidence_hash", report)
        self.assertEqual(len(report["evidence_hash"]), 64)

if __name__ == "__main__":
    unittest.main()
