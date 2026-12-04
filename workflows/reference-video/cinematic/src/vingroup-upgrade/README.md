# Vingroup upgrade renderer

Entry: `src/vingroup-upgrade-entry.tsx`. Compositions: `VingroupUpgrade` (1920×1080) and `VingroupUpgradeSquare` (1080×1080). Silent picture only; parent owns narration, mix and final QA.

Run from `workflows/reference-video/cinematic`:

```powershell
node scripts/render-vingroup-upgrade.mjs still main u01,u05,u10,u13,u21,u25
node scripts/render-vingroup-upgrade.mjs still square u01,u10,u13,u21,u25
node scripts/render-vingroup-upgrade.mjs proof main u10,u21,u25
node scripts/render-vingroup-upgrade.mjs full main
node scripts/render-vingroup-upgrade.mjs full square
```

Default timeline: `public/vingroup-upgrade/timeline.json`. Default output: repository `videos/2026-11-23-vingroup-75-ty/r02/renderer-upgrade/`. Use `--out ABS_DIR` for a new review folder to preserve prior outputs, `--timeline ABS_JSON` to select another supplied plan, `--frame N` for a particular global still frame, and `--concurrency N` to set render workers. `--browser ABS_EXE` overrides the installed Chrome Headless Shell path copied from the previous production script. `--reuse-bundle` is explicit and should only be used when source and bundled assets have not changed.

All scene, shot, caption and cue positions are GLOBAL seconds. `shot.startFrom` is source-relative seconds, converted once to frames on `OffthreadVideo` inside the global shot Sequence. Shots never loop or stretch. Scene and shot coverage is validated in frames. A retimed parent plan requires no code amendment.

Existing contract supported. Optional `scene.sourceLabel` overrides human-readable `scene.source`; extra parent keys such as `sourceKey` are harmless. Fonts are discovered under `public/vingroup-upgrade/`: `BeVietnamPro-Bold.ttf` and `Baloo2-ExtraBold.ttf` are required. Persistent canonical owl: `vingroup-upgrade/brand/cu-den-canonical-transparent-tight.png`. **No inserted logo layer or logo asset requirement in either format.** Any intrinsic mark in supplied footage/photos must be handled in the assets by the parent.

Source detail scenes use `expense.png`, `paid.png`, `cfo.png`, `support.png`. The thin rows have an explicit original-unit/current-comparative-period label; support uses the parent's tight Note 34 crop, not the unreadable full page. Preserve source column ordering when replacing these crops.

Footage establishes for 1.6 seconds before compact diagrams where relevant. Construction adds floors and allocates borrowing cost to the developing asset; timing mechanisms move collection later while maturity remains fixed; funding has separate incoming/outgoing token motion and a distinct net result. All motion is deterministic and seekable. The square has one outer headline and one outer subtitle; its inner 16:9 picture suppresses both duplicates.

Verification performed: targeted strict TypeScript, ESLint and render-script syntax checks; actual supplied 13,212-frame timeline accepted by metadata validation; twelve no-logo actual-timeline stills inspected (u01/u10/u13/u21/u25/u30 in each format), plus earlier source/detail and smoke frames. Three full-scene silent half-resolution proofs rendered for the mechanisms. No continuous listening or aesthetic/user-approval claim. Parent must verify final timing, source crops on mobile, intrinsic brand masking, all caption intervals and final encoded deliverables.
