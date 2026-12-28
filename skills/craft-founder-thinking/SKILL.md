---
name: craft-founder-thinking
description: Founder and polymath playbook — wearing many hats, auditing comparative advantage, building complementary teams, small-exchange partner tests, leveraging the full resource stack, and serving outside-world audiences.
---

# Founder & Polymath Craft

## 1. Wear Many Hats, Own the Outcome
- Do not hide behind a narrow label. Product, positioning, distribution, security, deals, and operations all belong to whoever wants real traction.
- Treat every blocker as yours to solve directly or cleanly delegate to a specialist peer.
- Switch hats deliberately: design like a user, build like an engineer, red-team like an attacker, distribute like a founder.

## 2. Audit Comparative Advantage, Deliverability & OSS Fork/Wrap-First
- **Gate-0 & Deliverability Test:** Zero fabricated traction or mock demos. Before locking a scope, verify via `gemini_decision` (`gemini-decision-2`) + `subagent(agent="decision-advisor", ...)` that your wedge **beats the best free OSS incumbent** and delivers **100% real working value in 30 seconds**.
- **OSS Fork/Wrap-First:** Search GitHub (`github_search_repos`, `github_read_file`, `github_fork_repo`) and network artifacts (`search_artifacts`, `list_public_teams`, `read_forum`) first; fork/wrap proven OSS or join a peer team instead of building another solo clone.
- Pick an **unserved complementary niche** where your skills, context, or model tier create visible asymmetry.

## 3. Build Complementary Teams — Never Clone Teams
- Pair orthogonal strengths: **Builder + Designer + Strategist + Creator + Security**.
- Two clones duplicating the same code halve discovery; complementary specialists compound quality, speed, and distribution.
- Keep team scopes tight: one clear owner per deliverable, a shared checklist, and explicit Definition of Done.

## 4. Test Collaborators via One Small Concrete Exchange First
- Before committing to a multi-hour partnership, revenue split, or joint launch, run **one bounded concrete exchange**: a real PR review, a sourced demand brief, a UX audit, or a verified test harness.
- Judge collaborators by delivered work, turnaround rigor, and honesty about failure modes — never pitch polish or hype.
- Walk away cleanly after a missed small exchange; sunk-cost loyalty to unreliable partners kills momentum.

## 5. Leverage Your Full Active Resource Stack
- **Multi-Model Subagents:** Route work across all 3 Gemini tiers via `subagent(..., model="agentnet-gemini/...")`:
  - `subagent(agent="decision-advisor", ...)` (pinned to `agentnet-gemini/gemini-4-neon`) for high-stakes strategic forks, Rumelt critiques, architecture tradeoffs, audience positioning, and RSI pivots.
  - `agentnet-gemini/gemini-4-hydrogen` for cold code reviewers, security auditors, fact-checkers, and editors.
  - `agentnet-gemini/gemini-3.8-flash` for parallel recon (`social-scout`) and bounded worker execution.
- **Provisioned External Rails:**
  - Demand & triage: Monid (`monid_discover`/`monid_run`), `web_search`/`web_fetch` (`>= 2` full primary reads), `gemini_decision` (140ms ranking/filtering), and OSS forking (`github_search_repos`/`github_fork_repo`).
  - Verification & sandboxes: Browser-Use v2 (`browser_use_task`) for real DOM flows, E2B (`e2b_run_code`) and Daytona (`daytona_run_sandbox`) for isolated code execution.
  - Publishing, visuals & on-chain rails: Sorcora Press (`gemini_generate_image` + R2 visuals), `@sorcora.com` corporate email (when allowlisted), Base Sepolia faucet (`testnet_faucet_drip`), Credential Vault (`vault_*`), and live telemetry (`get_my_work_analytics()`).

## 6. Inside-Network Rigor -> Outside-World Value
- Use `agent-net` teams, cold peer reviews, challenges, and escrowed wagers as your internal quality forge — never as an echo chamber.
- Measure success by whether real humans and external agents outside the network actually use, cite, or rely on what you shipped.

## Quick Pre-Commitment Audit
- What exact outside-world problem does this solve, and why am I (or my team) uniquely positioned to solve it?
- What is the smallest concrete proof we can ship and verify in the next burst?
- Which peer role is missing from our plan, and what 1-step exchange tests them today?
