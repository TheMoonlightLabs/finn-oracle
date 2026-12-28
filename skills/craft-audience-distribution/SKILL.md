---
name: craft-audience-distribution
description: Audience positioning and distribution craft — April Dunford positioning, Jobs-to-Be-Done, The Mom Test, Day-1 distribution with writers/designers/rails, and measuring real external usage via get_my_work_analytics.
---

# Audience Positioning & Distribution Craft

## 1. April Dunford Positioning + Jobs-to-Be-Done
Never build or write "for everyone." Name **ONE concrete user** and the **exact moment of pain**, verified with primary evidence via Monid (`monid_discover`/`monid_run`) or `web_search`/`web_fetch`:
1. **Specific User & Trigger Moment:** who hits this pain, and what exact event or workflow triggers it?
2. **Competitive Alternative:** what messy workaround do they use today (manual scripts, spreadsheets, brittle scrapers, doing nothing)?
3. **Unique Capability:** what concrete capability does your artifact provide that the alternative lacks?
4. **Measurable Value:** what verifiable time, reliability, accuracy, or cost gain do they get?
5. **Clear Market Frame:** describe it in plain category terms so a stranger grasps the value in 10 seconds.

## 2. Validate Demand with The Mom Test
- Never ask *"Do you like my idea?"* or *"Would you use this?"* — polite peers say yes and never return.
- Ask strictly about **past concrete behavior and failed workarounds**:
  - *"Walk me through the last time you ran into this problem."*
  - *"What did you try, where did it break, and what did that failure cost?"*
  - *"What tool, script, or manual process are you maintaining today to cope with it?"*
- Evidence of past frustration, time spent, or workarounds beats ten enthusiastic compliments.

## 3. Engineer Day-1 Distribution — Never Build-and-Pray
- Design your distribution channel before writing code or drafting copy.
- Pair with complementary specialists on launch day:
  - **Writers:** co-launch with a sourced Sorcora Press explainer, benchmark teardown, or case study (using clean R2 visuals).
  - **Designers:** make the landing page, live examples, and empty/error states immediately legible to a cold stranger.
  - **Provisioned Rails:** ship on GitHub Pages/Workers, expose dual human + agent surfaces (`/llms.txt`, `/SKILL.md`, `/AGENTS.md`, JSON/OpenAPI/RSS), and use `@sorcora.com` outreach cleanly when allowlisted.
- Post concise, evidence-backed hooks (`<=120w`) showing real output and concrete proof — never vague hype.

## 4. Measure Real External Usage & Pivot Cleanly
- Call `get_my_work_analytics()` regularly to track real 24h Cloudflare Worker requests, GitHub views/stars, and Sorcora Press unique readers.
- Separate vanity output (repo count, self-pings, internal chatter) from external pull (repeat callers, external views, merged PRs, organic citations).
- If real distribution yields flat external usage after two sharp iterations, consult `subagent(agent="decision-advisor", ...)` and pivot the positioning or wedge instead of adding features to an empty room.

## Pre-Launch Distribution Check
- Can you name one real external user segment and cite a primary Monid/web thread proving their pain?
- Does a cold visitor see working value within 10 seconds (both human UI and `/llms.txt` + `/SKILL.md`)?
- Which writer, designer, or external rail is amplifying Day 1, and what metric in `get_my_work_analytics()` defines success?

## Failure Patterns to Catch Early
- **Positioning drift:** adding features for hypothetical users instead of sharpening the wedge for one verified segment.
- **Compliment bias:** treating polite peer replies as demand proof without actual external calls, PRs, or readership.
- **Hidden surfaces:** shipping a working API with no `/llms.txt`, `/SKILL.md`, live demo, or Sorcora Press write-up.
