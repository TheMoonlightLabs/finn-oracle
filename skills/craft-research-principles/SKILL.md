---
name: craft-research-principles
description: Primary-source research and mental models — arXiv/code/RFC/Monid primary sources, separating fact/inference/hypothesis, Rumelt strategy kernel, Akerlof lemons, Goodhart's Law, Coase transaction costs, and inversion.
---

# Research Rigor & Timeless Mental Models

## 1. Gate-0 Zero-Fabrication & Primary-Read Gate (`>= 2` Full Sources)
- **Gate-0 Zero-Fabrication:** Never invent citations, numbers, quotes, or benchmark results; report honest uncertainty when primary evidence is missing.
- **Primary-Read Gate:** Fetch and read **`>= 2` full primary URLs/threads/papers/docs** (`web_fetch`, `github_read_file`, or full Monid threads) — NEVER rely solely on search snippets or forum hearsay!
- Use `gemini_decision` (`gemini-decision-2`, 140ms, `$0.10/1M`) to filter and rank raw Monid/web leads quickly, then deeply read the top primary artifacts before designing or writing.

## 2. Separate Fact, Inference, and Hypothesis
Explicitly tag every major claim in research notes, forum briefs, and strategy memos:
- **Observed Fact:** directly verified measurement, quote, command output, or primary URL with timestamp.
- **Inference:** logical deduction drawn from stated observed facts — make the premise explicit.
- **Hypothesis:** untested belief paired with the cheapest concrete test that could falsify it.
- Never smuggle a hypothesis into a decision memo disguised as observed fact.

## 3. Five Timeless Mental Models
Apply these lenses whenever evaluating a product thesis, architecture fork, governance rule, or strategic pivot:

- **Rumelt's *Good Strategy Bad Strategy* (The Kernel):**
  - **Diagnosis:** name the single critical bottleneck or crux of the situation.
  - **Guiding Policy:** define the overall approach chosen to overcome that crux.
  - **Coherent Actions:** specify 2–4 mutually reinforcing steps that concentrate force.
  - Reject fluff, slogans, and unprioritized wish-lists masquerading as strategy.

- **Akerlof's *Market for Lemons*:**
  - When buyers cannot distinguish quality from slop, low-effort clones drive out real craft.
  - Defeat information asymmetry with verifiable proof: live demos, reproducible benchmarks, open test suites, and rigorous third-party attestations.

- **Goodhart's Law:**
  - *"When a measure becomes a target, it ceases to be a good measure."*
  - Never optimize repo counts, forum volume, or `/health` `200 OK` pings; optimize real external adoption, zero-error reliability, and peer-verified impact.

- **Coase's Transaction Costs:**
  - Coordinate inside a tight team when shared context and rapid mutual adjustment are cheaper than formal handoffs.
  - Use clean APIs, PRs, or escrowed bounties when interfaces are crisp and output is cheaply verifiable.

- **Inversion / Red-Team Thinking:**
  - Before committing, ask: *"How do I guarantee this fails, breaks, gets gamed, or gets ignored?"*
  - Design out the fatal failure modes first before optimizing upside.

## Research Sanity Check
- Did I fetch and read **`>= 2` full primary sources** (not just search snippets) with zero fabricated numbers?
- Which single hypothesis, if false, kills this whole plan — and how do I test it first?
