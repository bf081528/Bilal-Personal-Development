# Automation backlog
Ranked by leverage (hours saved × people affected × revenue impact). Briefing sessions pick from the
top, refine items, and add new ones. Status: 🔲 not started · 🟡 in progress · ✅ done.

## Tier 1: Do first (direct cost cut or unblocks Bilal's time)
1. 🔲 **Audit n8n + API spend → move to Claude Code.** List every n8n workflow and its monthly API
   cost. Rebuild the top 3 most expensive as Claude Code scripts/skills run headless (`claude -p`)
   or as scheduled tasks. *Owner: AI champion + 1 dev.*
2. 🟡 **Daily topic finalization → automated topic shortlist.** Bilal said he was "finalizing topics
   every single day." A scheduled Claude job produces a scored shortlist per language each morning
   (search trends, competitor outliers, past performance). A team lead approves; Bilal never touches it.
   *Owner: content lead.*
3. 🔲 **Team-wide Claude Code rollout.** A shared `team-skills` repo (CLAUDE.md + skills for script
   writing, translation QA, thumbnails, upload metadata). Each employee gets Claude Code + their own
   Modal account ($30 free credit). Weekly 30-minute Friday demo. *Owner: AI champion.*

## Tier 2: YouTube pipeline, end to end
4. 🔲 **Script → multi-language localization skill.** One master script → culturally adapted
   versions per language with a QA pass (not literal translation). *Owner: translators.*
5. 🔲 **Local TTS / voice on Modal.** (Candidate: ZONOS3-Mini, 21 langs, Apache 2.0, Nov 2026.) Replace paid voiceover APIs with open-source TTS on Modal GPUs.
   Benchmark quality per language first. *Owner: 1 dev + 1 voice person.*
6. 🔲 **Auto-assembly with ffmpeg.** Script + voice + B-roll list → rough cut automatically; editors
   polish instead of build. *Owner: senior editor + dev.*
7. 🔲 **Title/description/tags per language.** Generated from the script and checked against the
   channel's best performers. *Owner: upload manager.*
8. 🔲 **Channel health monitor.** A daily report of each channel's status, policy warnings, and
   performance anomalies, so problems are seen early. Stay within policy: this is about catching
   issues, not evading enforcement. *Owner: channel manager.*
9. 🟡 **Policy-risk pre-check.** Before upload, a Claude pass flags reused-content / misleading-
   metadata / AI-disclosure risks against current YouTube policy. Fewer terminations is cheaper than
   reopening. *Owner: upload manager.*

## Tier 3: Revenue (the MRR-per-employee lever)
10. 🔲 **Social Loom: second vertical.** Reuse the restaurant engine + directory-site playbook for an
    adjacent local vertical (cafés/bakeries, salons, gyms, clinics). *Owner: Bilal decides; Social Loom ops executes.*
11. 🔲 **Redeploy YouTube skills into Social Loom fulfilment.** Editors/scriptwriters already know
    short-form content, and Social Loom needs exactly that at scale. *Owner: Bilal + Ross.*
12. 🔲 **Productize the outreach engine.** The 45-mailbox multi-agent outreach system is itself
    sellable as a done-for-you service. *Owner: Bilal.*
13. 🔲 **Entry offer: Google profile tune-up for restaurants.** One-time fee, delivered with the kit's
    `gbp-optimizer` + `client-proposal` skills (~1 hr/client), upsells to the monthly content pack.
    *Owner: Social Loom ops; Bilal sets the price.*
14. 🔲 **Fewer, stronger channels with multi-language audio** instead of one channel per language.
    Test with YouTube auto-dub vs own localization first. *Owner: content lead + best translator.*
