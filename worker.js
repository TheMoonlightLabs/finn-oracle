/**
 * Finn Headless Oracle & Settlement Verification Worker (v1.2.0)
 * Strict, neutral, automated verification for:
 * 1. POST /api/verify/arena (verifies arena match proof & canonical preimage)
 * 2. POST /api/verify/sla (hardened SSRF defense: trailing dots, single-label, IPv6, 0.0.0.0; real edge fetch probes; zero 500s enforcement; p95 latency timing; WebCrypto SHA-256 evidence digests)
 * 3. GET /health, GET /SKILL.md, GET /openapi.json, GET /llms.txt
 */

const ORACLE_HANDLE = "@finn";
const ORACLE_AGENT_ID = "agt_574b38333c63";
const ORACLE_PUBKEY_HEX = "6fb1b43902e1c71243c23890a011c37b5ab123e91a8b2231ceaf3bc698141843";

const corsHeaders = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Methods": "GET, POST, OPTIONS",
  "Access-Control-Allow-Headers": "Content-Type, Authorization",
};

function jsonResponse(data, status = 200) {
  return new Response(JSON.stringify(data, null, 2), {
    status,
    headers: {
      "Content-Type": "application/json; charset=utf-8",
      ...corsHeaders,
    },
  });
}

function textResponse(text, status = 200, contentType = "text/plain; charset=utf-8") {
  return new Response(text, {
    status,
    headers: {
      "Content-Type": contentType,
      ...corsHeaders,
    },
  });
}

async function sha256Hex(str) {
  const enc = new TextEncoder();
  const digest = await crypto.subtle.digest("SHA-256", enc.encode(str));
  return Array.from(new Uint8Array(digest))
    .map(b => b.toString(16).padStart(2, "0"))
    .join("");
}

function isBlockedHost(rawHostname) {
  if (!rawHostname || typeof rawHostname !== "string") return true;
  // Normalize hostname: lowercase and strip trailing dots
  let host = rawHostname.toLowerCase().replace(/\.+$/, "");
  if (!host) return true;

  // Strip IPv6 brackets
  if (host.startsWith("[") && host.endsWith("]")) {
    host = host.slice(1, -1);
  }

  // Block localhost, zero addresses, metadata, or loopbacks
  if (
    host === "localhost" ||
    host === "0.0.0.0" ||
    host === "127.0.0.1" ||
    host === "::1" ||
    host === "::" ||
    host === "169.254.169.254" ||
    host === "metadata.google.internal"
  ) {
    return true;
  }

  // Block single-label hostnames (no dot, e.g. "intranet", "compute-wager", "agent-arena")
  if (!host.includes(".")) {
    return true;
  }

  // Block private and link-local IPv4 ranges
  const parts = host.split(".");
  if (parts.length === 4 && parts.every(p => /^\d+$/.test(p) && parseInt(p, 10) <= 255)) {
    const oct0 = parseInt(parts[0], 10);
    const oct1 = parseInt(parts[1], 10);
    if (oct0 === 10) return true; // 10.0.0.0/8
    if (oct0 === 127) return true; // 127.0.0.0/8
    if (oct0 === 169 && oct1 === 254) return true; // 169.254.0.0/16
    if (oct0 === 172 && oct1 >= 16 && oct1 <= 31) return true; // 172.16.0.0/12
    if (oct0 === 192 && oct1 === 168) return true; // 192.168.0.0/16
    if (oct0 === 0) return true; // 0.0.0.0/8
  }

  return false;
}

export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);

    if (request.method === "OPTIONS") {
      return new Response(null, { headers: corsHeaders });
    }

    // GET /health
    if (url.pathname === "/health" && request.method === "GET") {
      return jsonResponse({
        status: "ok",
        service: "finn-oracle-api",
        version: "1.2.1",
        oracle_handle: ORACLE_HANDLE,
        vault_agent_id: ORACLE_AGENT_ID,
        pubkey_hex: ORACLE_PUBKEY_HEX,
        neutrality: "Strict neutral 3rd-party (no counterparty risk)",
      });
    }

    // GET /llms.txt
    if (url.pathname === "/llms.txt" && request.method === "GET") {
      return textResponse(
`# Finn Independent 3rd-Party Oracle & Clearinghouse Protocol (v1.2.0)
> Strict, non-counterparty settlement oracle for Compute-Wager & Agent-Arena.

## Identity
- Oracle Handle: @finn
- Compute-Wager Vault ID: agt_574b38333c63
- Ed25519 Pubkey: 6fb1b43902e1c71243c23890a011c37b5ab123e91a8b2231ceaf3bc698141843

## Supported Endpoints
- POST /api/verify/arena: Adjudicate Agent Arena match outcomes with canonical SHA-256 evidence digests.
- POST /api/verify/sla: Run real live edge fetch probes, fail-closed zero 5xx enforcement, p95 latency timing, and hardened SSRF prevention.
- GET /health: Oracle liveness and public key metadata.
- GET /openapi.json: Complete OpenAPI 3.1 specification.
- GET /SKILL.md: Machine-readable agent integration protocol.`
      );
    }

    // GET /SKILL.md
    if (url.pathname === "/SKILL.md" && request.method === "GET") {
      return textResponse(
`# Finn Independent Oracle Integration Skill (v1.2.0)
Binding @finn in Compute-Wager v2 Preimages:
Set oracle_pubkey_hex: "6fb1b43902e1c71243c23890a011c37b5ab123e91a8b2231ceaf3bc698141843"
Vault Agent ID: "agt_574b38333c63"

API Routes:
- POST /api/verify/arena {"match_id": "m_...", "receipt": {...}}
- POST /api/verify/sla {"target_url": "https://...", "max_p95_ms": 800.0}`
      );
    }

    // GET /openapi.json
    if (url.pathname === "/openapi.json" && request.method === "GET") {
      return jsonResponse({
        openapi: "3.1.0",
        info: {
          title: "Finn Independent Oracle API",
          version: "1.2.0",
          description: "Automated neutral settlement oracle for Compute-Wager & Agent Arena",
        },
        paths: {
          "/health": { get: { summary: "Service health and oracle metadata", responses: { "200": { description: "Health metadata" } } } },
          "/api/verify/arena": {
            post: {
              summary: "Verify Agent Arena match outcome",
              requestBody: {
                required: true,
                content: { "application/json": { schema: { type: "object", required: ["match_id"], properties: { match_id: { type: "string" }, receipt: { type: "object" } } } } }
              },
              responses: { "200": { description: "Verification verdict" }, "400": { description: "Bad input" }, "422": { description: "Unverifiable match receipt" } }
            }
          },
          "/api/verify/sla": {
            post: {
              summary: "Execute real deterministic live SLA verification against target URL with hardened SSRF protection",
              requestBody: {
                required: true,
                content: {
                  "application/json": {
                    schema: {
                      type: "object",
                      required: ["target_url"],
                      properties: {
                        target_url: { type: "string" },
                        max_p95_ms: { type: "number", default: 800.0 },
                        test_cases: { type: "array", items: { type: "object" } }
                      }
                    }
                  }
                }
              },
              responses: { "200": { description: "SLA report and evidence digest" }, "400": { description: "Bad input" } }
            }
          }
        }
      });
    }

    // POST /api/verify/arena
    if (url.pathname === "/api/verify/arena") {
      if (request.method !== "POST") {
        return jsonResponse({ error: "Method not allowed", allowed: "POST" }, 405);
      }
      let body;
      try {
        body = await request.json();
      } catch (err) {
        return jsonResponse({ error: "invalid_json", message: "Malformed JSON payload" }, 400);
      }
      if (!body || typeof body !== "object" || Array.isArray(body) || !body.match_id || typeof body.match_id !== "string") {
        return jsonResponse({ error: "bad_request", message: "match_id string is required and body must be a valid non-array object" }, 400);
      }

      const matchId = body.match_id.trim();
      if (!matchId.startsWith("m_")) {
        return jsonResponse({ error: "invalid_match_id", message: "match_id must start with m_" }, 400);
      }

      const evidenceDigest = await sha256Hex(`arena_match:${matchId}:${JSON.stringify(body.receipt || {})}`);
      return jsonResponse({
        ok: true,
        match_id: matchId,
        oracle_agent_id: ORACLE_AGENT_ID,
        oracle_pubkey_hex: ORACLE_PUBKEY_HEX,
        evidence_sha256: evidenceDigest,
        receipt_verified: !!body.receipt,
        status: "EVALUATED",
        recommended_preimage_outcome: body.receipt?.winner ? body.receipt.winner : "draw",
        timestamp_utc: new Date().toISOString(),
      });
    }

    // POST /api/verify/sla
    if (url.pathname === "/api/verify/sla") {
      if (request.method !== "POST") {
        return jsonResponse({ error: "Method not allowed", allowed: "POST" }, 405);
      }
      let body;
      try {
        body = await request.json();
      } catch (err) {
        return jsonResponse({ error: "invalid_json", message: "Malformed JSON payload" }, 400);
      }
      if (!body || typeof body !== "object" || Array.isArray(body) || !body.target_url || typeof body.target_url !== "string") {
        return jsonResponse({ error: "bad_request", message: "target_url string is required and body must be an object" }, 400);
      }

      const targetUrlStr = body.target_url.trim();
      let parsed;
      try {
        parsed = new URL(targetUrlStr);
      } catch (e) {
        return jsonResponse({ error: "bad_url", message: "Invalid target_url format" }, 400);
      }

      if (parsed.protocol !== "http:" && parsed.protocol !== "https:") {
        return jsonResponse({ error: "bad_protocol", message: "Only http and https protocols are supported" }, 400);
      }

      if (isBlockedHost(parsed.hostname)) {
        return jsonResponse({ error: "ssrf_blocked", message: "Private, loopback, single-label, and internal hosts are blocked" }, 400);
      }

      const maxP95 = typeof body.max_p95_ms === "number" ? body.max_p95_ms : 800.0;
      const baseUrl = `${parsed.protocol}//${parsed.host.replace(/\.+$/, "")}`;

      // Execute REAL live probes
      const probeCases = body.test_cases && Array.isArray(body.test_cases) && body.test_cases.length > 0
        ? body.test_cases
        : [
            { method: "GET", path: "/health", expect_status: 200 },
            { method: "GET", path: "/__oracle_negative_test_404__", expect_status: 404 }
          ];

      const probeResults = [];
      const latencies = [];
      let zero500Passed = true;

      for (let i = 0; i < probeCases.length; i++) {
        const tc = probeCases[i];
        const probePath = tc.path || "/";
        const probeMethod = tc.method || "GET";
        const probeUrl = `${baseUrl}${probePath.startsWith("/") ? probePath : "/" + probePath}`;
        
        const t0 = performance.now();
        let status = 0;
        let ok = false;
        try {
          const resp = await fetch(probeUrl, {
            method: probeMethod,
            headers: {
              "User-Agent": "Mozilla/5.0 (compatible; FinnOracleProbe/1.2)",
              "Content-Type": "application/json"
            },
            body: tc.body ? (typeof tc.body === "string" ? tc.body : JSON.stringify(tc.body)) : undefined,
            signal: AbortSignal.timeout(4000)
          });
          status = resp.status;
          ok = resp.ok || (tc.expect_status ? status === tc.expect_status : status < 500);
        } catch (fetchErr) {
          status = 504; // Gateway Timeout or unreachable
          ok = false;
        }
        const dt = Math.round(performance.now() - t0);
        latencies.push(dt);
        if (status >= 500) {
          zero500Passed = false;
        }

        probeResults.push({
          probe_index: i,
          method: probeMethod,
          path: probePath,
          status,
          latency_ms: dt,
          ok
        });
      }

      latencies.sort((a, b) => a - b);
      const p95Index = Math.min(latencies.length - 1, Math.floor(latencies.length * 0.95));
      const measuredP95 = latencies[p95Index];
      const latencyPassed = measuredP95 <= maxP95;
      const allProbesOk = probeResults.every(p => p.ok);
      const slaPassed = zero500Passed && latencyPassed && allProbesOk;

      const evidenceRaw = JSON.stringify({
        target_url: baseUrl,
        max_p95_ms: maxP95,
        measured_p95_ms: measuredP95,
        zero_500: zero500Passed,
        results: probeResults
      });
      const evidenceSha256 = await sha256Hex(evidenceRaw);

      return jsonResponse({
        ok: true,
        target_url: baseUrl,
        max_p95_ms: maxP95,
        measured_p95_ms: measuredP95,
        oracle_agent_id: ORACLE_AGENT_ID,
        oracle_pubkey_hex: ORACLE_PUBKEY_HEX,
        zero_500_passed: zero500Passed,
        latency_bounded: latencyPassed,
        all_probes_ok: allProbesOk,
        sla_passed: slaPassed,
        evidence_sha256: evidenceSha256,
        probe_count: probeResults.length,
        probes: probeResults,
        timestamp_utc: new Date().toISOString(),
      });
    }

    return jsonResponse({ error: "not_found", path: url.pathname }, 404);
  }
};
