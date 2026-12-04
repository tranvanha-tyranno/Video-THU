**Latest Vingroup direction (24/11/2026):** user approved the three-scene hybrid r05 and requested the full film. Current completed local delivery is `videos/2026-11-23-vingroup-75-ty/r06-hybrid-full/exports/`, both16:9and1:1,440.2s. Use [hybrid rules](cinematic/src/reference-ova6/HYBRID-PRODUCTION.md), [operating prompt](OVA_PROJECT_PROMPT.md), `vingroup_hybrid_full.py` and `cinematic/src/vingroup-hybrid-film/`. Exact OVA6audio/captions retained, canonicalowl continuous, no logos. Fullfilm userfeedback remains pending; older r02/r03/r04 are rejected/superseded history. Sources, current verification and bounded review scope are saved in the batch.

>24/11/2026 — Latest Vingroup correction r10: r09 rejected for text load, unrelated foreign stock and crowded models. Follow [VINGROUP_CLARITY_FILM.md](VINGROUP_CLARITY_FILM.md), isolated src/vingroup-clarity-film; exact existing audio,6verified entity-context photos, no stock action footage, no burned full-sentence captions, sequential causal focus. Previous critic/technical closures do not equal user approval.

>24/11/2026 — Vingroup remake r09: latest user requires a balanced combination of real media and substantial native simulations, explicitly rejecting both all-photo and all-model forms. User-supplied OVA context is retained; only16:9, no logos, under10min remain direct overrides. Current workflow: [VINGROUP_DOCUMENTARY_FILM.md](VINGROUP_DOCUMENTARY_FILM.md); content/context: [OVA_PROJECT_PROMPT.md](OVA_PROJECT_PROMPT.md). r08 and photo-led r09 first proofs are rejected history. New local master is not user-approved merely because it renders.

# Explainer production workflows

First complete OVA-6 film: [Vingroup under10minutes](VINGROUP_OVA6.md), with local OVA-6 voice, persistent owl, original2D process scenes and primary financial-statement cutaways. Batch `videos/2026-11-23-vingroup-75-ty/` retains sources, exact takes, timeline, render repairs and final-MP4 verification. Its appearance/voice are pending user feedback; reuse the method and verify each new topic's figures rather than carrying this film's historical numbers forward.

**Latest mandatory reference (23/11/2026):** the user's OVA-6 nail explainer replaces incompatible older visual/narrator defaults. Read the [style bible](cinematic/src/reference-ova6/STYLE-BIBLE.md), [voice direction](cinematic/src/reference-ova6/VOICE-DIRECTION.md) and [19-block evidence study](../../docs/video-references/2026-11-23-ova6-nail/BLOCK-BY-BLOCK.md) first. The user's supplied owl must be visible throughout the current video. The reference study is not a completed voice clone or permission to copy reference branding. Reproduce measurements with `python workflows/reference-video/study_ova6.py prepare`, then `visual`, `audio`, `asr`, and finally `finalize`.

This directory contains reusable Python production, review, repair and research
tools plus the Remotion source project in `cinematic/`. Selected latest exports,
production assets, original compressed audio and selected exact final mixes are archived with Git LFS alongside
batch records. Superseded renders, expanded intermediate WAVs, downloaded reference
videos, credentials, browser sessions, the local learning ledger and duplicate
renderer bundles stay local. See [repository storage](../../docs/repository-storage.md).

Before planning or executing any video task, read the [18-repo video toolkit catalog](cinematic/src/VIDEO-TOOLKIT-REPOS.md) to select existing tools for capture, highlight/cut detection, reframing, tracking, audio cleanup, captions, code-based editing, and delivery.

For new documentary and explainer visuals, use the [visual production guide in
Remotion src](cinematic/src/DUNG-HINH-TAI-LIEU.md). It links the working map,
photo and simulation examples alongside a source checklist and narration cues.

Latest content correction: read [CONTENT_FIRST.md](CONTENT_FIRST.md) and the
dated chapter analyses in `docs/video-references/2026-11-14-content-study/`.
The user rejected unfocused writing and requires clear sections with an argument,
concrete example, emphasis and causal bridge. New timed narration through
`eleven_audio.generate` requires a reviewed, matching `editorial-map.json`;
existing exact takes/cache remain reusable. This is research and script workflow
work, not approval or production of a new film.

Latest complete bread-film rewrite: read [BREAD_DOCUMENTARY.md](BREAD_DOCUMENTARY.md).
The subsequent user upgrade is [BREAD_LAB.md](BREAD_LAB.md): richer visible
information, eight causal simulation families, web-downloaded CC0 Foley and
OpenAI narration. Both supplied keys were rejected401; any retained-voice visual
preview is explicitly provisional until OpenAI speech succeeds.
The user now requires real moving footage, a continuous bakery story, natural
emphasis, no cartoon cast/subtitles, and no separate long opening disclaimer.
The new isolated branch is `bread_documentary.py` / `src/bread-documentary/`.
After ElevenLabs quota blocked chapter three, the user explicitly authorized a
different Vietnamese voice for this film. Its five final takes use consistent
`vi-VN-NamMinhNeural` at `+8%` synthesis rate, with no post-synthesis time stretch;
`active-generation-plan.json` selects them. The two Nhật Phong takes and failure
receipts remain retained. This batch-specific override leaves Nhật Phong as the
default for other explainers. Voice quality still awaits listening/user feedback.

For the retained economics trial, read [ECONOMY_STORY.md](ECONOMY_STORY.md).
The still-cast r03 was subsequently rejected; motion r06 is pending feedback.
Its isolated renderer bundles Vietnamese Be Vietnam Pro fonts. Previous source
families and their acceptance/rejection history remain retained.

## Current finance options

Read [FINANCE_STYLES.md](FINANCE_STYLES.md) and
[finance-styles.profile.json](finance-styles.profile.json). The first minimalist
preview was criticized as slide-like, and the first human cast needs a redesign.
The user selected **expressive, slightly humorous comic characters** for the
revision. The new artwork and motion proofs still await user feedback.

- `cinematic/src/finance-flow/`: continuous money/receipt actions using exact
  narration cues; `FlowFilm` supports a supplied timeline.
- `cinematic/src/finance-cast-v2/` and `finance-comic/`: two new adult comic leads,
  expressive poses and palm anchors for held props.
- `cinematic/src/finance-cast/`: the original thirty-character library, retained
  for comparison rather than marked aesthetically approved.
- `finance_style_reset.py`: frozen source snapshots, preflight stills, sequential
  local rendering and full technical checks for the short motion comparison.

The batch-specific demo commands reuse local narration, alignment, music and
source receipts under `videos/`. Those files are required to reproduce an
existing export. Published media are fetched with `git lfs pull`; filtered historical
exports and intermediate stems still require the retained local files. Installing
dependencies does not regenerate them. A code-only checkout can compile and run offline tests.
New paid narration is only requested by explicit audio generation commands;
unresolved-call guards and matching caches prevent blind duplicate retries.

## Chuẩn bị video mới

1. Chốt chủ đề, đối tượng, độ dài, tỉ lệ khung hình, giọng đọc và tư liệu có sẵn.
2. Viết câu hỏi trung tâm và kịch bản. Gắn từng đoạn lời với một hành động,
   ví dụ hoặc mô phỏng cụ thể. Kết bằng câu trả lời hoặc lời mời thảo luận.
3. Dùng Remotion cho các explainer hiện có. Tham khảo iArt cho nhịp dựng, chữ
   động và biểu đồ. Dùng mẫu HyperFrames của Auto Compare Video khi brief cần
   clip dọc so sánh hai khái niệm. Chọn một renderer cho mỗi composition.
4. Với video có lời, căn cảnh vào bản thu thực tế. Kiểm tra đoạn mở, chuyển
   cảnh, đoạn dày thông tin và kết bằng preview có âm thanh rồi chạy QA bản xuất.

Xem [bộ skill và template](../../docs/video-skills/2026-11-22/README.md) để chọn
đúng tài liệu theo loại video.

## Setup and offline checks

### Remotion agent skill

The [official Remotion skill](https://github.com/remotion-dev/skills/tree/6f55706d1069e512430582ad86e4e57dc07afe1b/skills/remotion-best-practices)
(4.0.545) is installed locally at `.agents/skills/remotion-best-practices/`
from the repository root. On a checkout without that folder, use the bundled
Remotion skill or the pinned upstream link above. The skill version is independent
of the renderer version in `cinematic/package.json`.

- For composition changes, use the markup reference for frame-driven animation
  and keep scene boundaries aligned to the batch's narration cues.
- For preview and export, use the Studio and rendering references with the
  batch's existing entry point and timeline. Inspect representative moving scenes
  with their audio before rendering the full video, then run the batch's QA.
- Check example APIs against the installed renderer version before using them.

See the [video skill library](../../docs/video-skills/2026-11-22/README.md) for
iArt motion techniques, the inference.sh provider reference and a Vietnamese
HyperFrames comparison template.

### Local verification

From the repository root, use Python 3.11+ and the Node version required by
`cinematic/package.json`:

```powershell
python -m pip install -r workflows/reference-video/requirements.txt
npm --prefix workflows/reference-video/cinematic ci
python -X utf8 -B -m pytest workflows/reference-video -q
```

From `workflows/reference-video/cinematic/`:

```powershell
npx tsc --noEmit
npx remotion studio src/finance-reset-entry.tsx --no-open
```

Small timeline JSON files in `cinematic/public/` support legacy composition
imports and clean-checkout type checking. Their referenced media are local
production assets; installing dependencies alone does not make those films
renderable. Source data such as geographic boundaries and font metrics remain
under `cinematic/src/`.

## Other production branches

- [PRODUCTION.md](PRODUCTION.md): sourced photographs/gallery and exact-take
  narration, with [LEARNING_LOOP.md](LEARNING_LOOP.md) for evidence-backed lessons.
- [APPROVED_BASELINE.md](APPROVED_BASELINE.md): pinned Nhật Phong narration and
  speech-first sound approach; later topic-specific visual instructions apply.
- [CHINA_VARIETY.md](CHINA_VARIETY.md): content-specific animated compositions.
- [REFERENCE_LEARNING.md](REFERENCE_LEARNING.md): reference-study scope and limits.

Legacy/rejected implementations remain available for history. Technical passes,
sampled frame inspection, continuous audiovisual review and explicit user
approval are separate records. Do not promote an old or new preview to approved
based only on its successful render.

24/11/2026: Vingroup r06 bị từ chối theo6điểm. Quy trình mới: [VINGROUP_DIRECTED.md](VINGROUP_DIRECTED.md); renderer `cinematic/src/vingroup-directed/`, runner `vingroup_directed.py`. r07 xuất16:9/1:1 351,3s, technical QA passed, user feedback pending. Không tự coi là duyệt thẩm mỹ.

24/11/2026 — R07 bị người dùng từ chối vì tái diễn video dạng slide. CHỈ16:9 ngang. Quy trình thay thế: [VINGROUP_ACTION_FILM.md](VINGROUP_ACTION_FILM.md), runner vingroup_action_film.py, renderer cinematic/src/vingroup-action-film/. Giữ exact r07 narration/mix cho lần sửa hình, giữ mọi batch cũ. Không suy aesthetic approval từ QA kỹ thuật.
