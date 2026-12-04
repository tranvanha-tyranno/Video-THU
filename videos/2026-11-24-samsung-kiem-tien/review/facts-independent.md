# Independent Samsung factual/editorial review

Review date: 2026-11-24, Asia/Saigon. Scope: pre-TTS factual/editorial review only. **Verdict: one P1 spoken-source error must be corrected before TTS (s09). The five requested rounded figures are supported.** No production files were edited.

## Actual read scope and version

- Read the applicable latest project rules in `AGENTS.md`, Samsung brief, video-director skill and critic guidance. Older historical instruction output was partly truncated; this is not a claim to have exhaustively re-reviewed every historical production record. Current user authorization to produce the film supersedes the brief's earlier save-only status; this review introduces no permission gate.
- Read all 31 scene narration texts, titles and evidence identifiers in `content.json`, and the complete `script.txt`, after they appeared during this review. JSON SHA-256: `c5e84faa1f251c33be34defb142f4c279d03f4da2124c0da3221f078477ffa6e` (29,750 bytes). Script SHA-256: `279f3533119eef6c969563375597fb20a3c672560cb04ec076c4bee33e7178a3` (15,369 bytes). Findings refer to this snapshot.
- Independently read relevant official financial-statement tables, review/audit reports, earnings-deck pages and official explanatory articles below. PDFs were fetched into memory for text extraction and hashing; no source PDFs or large media were saved. Web PDF screenshot requests did not produce inspectable images in this review's output; **no claim of visual inspection of report cells/crops**.
- No narration audio, animation, final frames, continuous playback, licensing dossier, owl continuity or logo clearance was reviewed. This cannot approve the film's aesthetic quality, factual rendering or release readiness.

## Primary documents and source hierarchy

All page references below are **physical PDF pages, counted from 1**, with printed footer numbers separately identified. Do not transfer a page number between the earnings deck and the financial statements.

| ID | Official source | Status / relevant location |
| --- | --- | --- |
| A | [Q1 2026 English consolidated statements](https://images.samsung.com/is/content/samsung/assets/global/ir/docs/2026_con_quarter01_all.pdf) | Independent interim review dated May 14, 2026; review report PDF pp3–4. Profit/loss PDF p8, printed p6; segment Note 27 PDF p63, printed p61; cash flow PDF pp14–15, printed pp12–13. |
| B | [FY2025 English consolidated statements](https://images.samsung.com/is/content/samsung/assets/global/ir/docs/2025_con_quarter04_all.pdf) | Audited; unmodified opinion, report dated February 12, 2026. Profit/loss PDF p9, actual footer p9. Its contents page says p7: use the actual page, not that contents entry. |
| C | [Q3 2026 Korean consolidated statements](https://images.samsung.com/kdp/ir/financial-info/2026/2026_con_quarter03_all.pdf) | Independent interim review dated November 13, 2026, PDF pp3–4; profit/loss PDF p8, DART footer p7. |
| D | [Q1 2026 earnings presentation](https://images.samsung.com/is/content/samsung/assets/global/ir/docs/2026_1Q_conference_eng.pdf) | Pre-external-review disclaimer at PDF p2. Total p5; DS p6/p7/p13; MX/NW **p10/p13**, not p6. Units KRW trillion. |
| E | [FY2025 earnings presentation](https://images.samsung.com/is/content/samsung/assets/global/ir/docs/2025_4Q_conference_eng.pdf) | PDF p5, full-year operating-profit block and annual chart, KRW trillion. |
| F | [Q3 2026 earnings presentation](https://images.samsung.com/is/content/samsung/assets/global/ir/docs/2026_3Q_conference_eng.pdf) | PDF p5 operating-profit block, KRW trillion. |

The [English financial-statements index](https://www.samsung.com/global/ir/financial-information/audited-financial-statements/) links A and B. At retrieval it lacked an active English Q3 link; C is available on Samsung's Korean official host. The index's generic FY2025 “Reviewed” link label does not override B's actual independent audit report. Interim review is less extensive than an audit: call A/C “soát xét”, B “kiểm toán”; do not call every result audited or immutable/final for all future purposes.

## Exact figures and table cells

Raw A/B/C KRW columns are **millions of won** (Korean `백만원`), not billions or trillions. Divide by 1,000,000 for KRW trillion / “nghìn tỷ won”. Avoid adjacent USD columns.

| Claim | Exact value / cell | Rounded narration | Finding |
| --- | --- | --- | --- |
| Q1 2026 consolidated operating profit | A PDF p8, `Operating profit`, first 2026 KRW column: **57,232,797 million** = 57.232797T | 57.2T | Verified against reviewed statements. |
| FY2025 consolidated operating profit | B PDF p9, `Operating profit`, 2025 KRW column: **43,601,051 million** = 43.601051T | 43.6T | Verified against audited statements. |
| Q1 2026 DS operating profit | A Note 27(A)(1), PDF p63: `Operating profit` × DS: **53,663,274 million** = 53.663274T | 53.7T | Verified; the division total, not HBM profit. |
| Q1 2026 MX + Networks operating profit | D PDF p10 graph, OP × 1Q26; or p13 right-hand operating-profit table, MX/NW × 1Q26 | 2.8T | Official combined business figure. A separately reports DX; it does not disclose MX/NW separately. No independently reviewed finer MX/NW amount established here. |
| Q3 2026 consolidated operating profit | C PDF p8, `Ⅳ. 영 업 이 익`, 2026 **3개월** column: **107,440,482 million** = 107.440482T | 107.4T | Verified against reviewed statements; use quarter, not cumulative column. |

Independent calculations: (57.2 / 43.6 − 1) = **31.1927%**, about 31.2%, using rounded figures; exact statements give **31.2647%**, about 31.3%. Say “cao hơn khoảng 31%”, not year-on-year growth. Exact DS/total = **93.7632%**, about 94%; this is a segment-to-consolidated operating-profit comparison, not a revenue share, cash share or HBM share.

## Required pre-TTS correction

**P1-01 — s09 has an incorrect spoken page attribution.** s08 identifies Q1 earnings-deck PDF p6. s09 then says “Cũng tại trang đó” for 2.8T MX/NW. Actual p6 shows **DX 3.0T**, not MX/NW 2.8T. MX/NW appears on **physical p10**, also on p13. The brief's “p6–7 DS/MX” shorthand is therefore incorrect for MX/NW. The number is right; its spoken source locator is wrong.

Minimal replacement for s09 opening, preserving the rest: **“Ở trang mười của cùng tài liệu, nhóm điện thoại và mạng viễn thông ghi nhận hai phẩy tám nghìn tỷ won lãi hoạt động.”** Display/crop D p10 and box the OP 1Q26 **2.8** endpoint with its period, OP label and units. Alternative: source both s08 and s09 to D p13 and change s08's spoken page to thirteen; its right-hand table contains both figures. Do not box the MX-only sales series or DX total.

**The other requested deck page checks are correct:** s08 DS on Q1 p6; s11 FY2025 total on FY deck p5 and Q1 total on Q1 deck p5; s28 Q3 total on Q3 deck p5. I fetched/extracted each page. These are earnings-presentation references, not financial-statement references.

## P2 improvements and source upgrade options

1. **Prefer reviewed/audited evidence for the core totals.** s11 can instead cite “Báo cáo tài chính hợp nhất năm 2025, trang chín của tệp…” and “Báo cáo tài chính hợp nhất quý một năm 2026, trang tám của tệp…”. s28 can cite “Báo cáo tài chính hợp nhất quý ba, trang tám của tệp…”. For s08, reviewed DS evidence is A PDF p63. Change the narration and displayed document together if choosing these upgrades. Existing deck page-five references are accurate and are not falsely described as audited in this snapshot; this is a stronger evidence choice, not a newly discovered numerical contradiction. Keep MX/NW attributed to company disclosure, not to a nonexistent separate reviewed segment row.
2. **s10 indicator consistency:** the sentence warning against interpreting the DS profit total as “doanh thu riêng của HBM” mixes profit and revenue. Prefer **“không biến một dòng lợi nhuận của cả mảng thành lợi nhuận riêng của HBM.”** Its preceding explanation already prevents the substantive error; this is P2 precision.
3. **s31 period qualification:** add “trong quý đang xét” to the question about the largest profit source. Otherwise the outro can sound like an evergreen claim about Samsung's business mix. Preserve the existing fixed farewell.
4. **Scene references are not a complete claims ledger.** Technical/mechanism scenes currently have `evidence: null`. That need not add spoken page numbers everywhere; do retain the official support below in the production source ledger. Labels such as “Minh họa” should accompany hypothetical orders, worker roles and the price/cost example in the finished visuals.

## Mechanism: supported bounds

The official [Q1 results release](https://news.samsung.com/global/samsung-electronics-announces-first-quarter-2026-results), April 30, 2026, sections on DS/Memory and MX, supports the company's account: AI-related demand, constrained availability, higher market prices/ASP and high-value products helped memory results. It discusses DRAM and NAND products, System LSI and Foundry separately. Attribute the explanation to Samsung; it is not an independently audited numerical decomposition of the profit increase. No source read here quantifies how much each price, shipment, cost or mix factor contributed.

The [Q3 results release](https://news.samsung.com/global/samsung-electronics-announces-third-quarter-2026-results), October 29, 2026, DS section, reiterates capacity constraints, AI-focused mix and server-driven price strength. Its forecasts for Q4/2027 must remain expectations. Do not backdate Q3 conditions or later product launches into Q1. The film's short historical update is appropriate.

- s12–s17: “processor needs data; bandwidth matters; HBM is one relevant product” is a valid explanatory simplification. Samsung's [HBM overview](https://semiconductor.samsung.com/dram/hbm/), opening technical description, supports stacked TSV architecture and high-throughput AI/HPC applications. Do not imply every AI server uses HBM, that HBM equals all DRAM/NAND, or that adding layers alone ensures performance or customer acceptance. Generic current product-page specs are not historical Q1 shipment proof.
- s22–s24: [Samsung's Fab Glossary](https://semiconductor.samsung.com/support/tools-resources/dictionary/semiconductors-101-part-7-all-about-the-fab-the-birthplace-of-semiconductor-chips/), cleanroom/FOUP/OHT sections, describes many process steps and controlled production. This supports a qualitative “cannot simply switch on extra supply” explanation. No exact Samsung expansion lead time, yield, rejection percentage, certification duration or customer deal has been verified. Keep the scenes explicitly illustrative, as written.
- s18–s20: 100 − 80 = 20; 120 − 80 = 40. Same volume, higher selling price, unchanged total modeled costs: revenue +20%, modeled profit +100%. The assumptions and cost sensitivity are explicit and sound. This is not a measured Samsung margin bridge. Avoid depicting the numbers as Samsung invoice prices or realized cash.
- s25: intersegment sales must be eliminated/reconciled. A Note 27 p63 reports Q1 intercompany revenue reconciliation **−11,016,691 million KRW**. Never add DX to its own MX/NW sub-business or sum gross division sales as consolidated sales. A's segment operating-profit presentation already adjusts intercompany transactions; do not present the DS profit as entirely unadjusted internal transfer profit.
- s03/s27: operating profit is an accrual income-statement measure; it is neither net profit nor spendable cash. A p14 reports net operating cash **40,274,106 million KRW**, distinct from the operating-profit cell. No cash-deposit animation should silently equate the two. The current narration makes the distinction correctly.
- s26: supply/demand reversal is a conditional economic scenario, not a Samsung forecast or investment recommendation. Its “nếu” language is appropriate.

## Overall script decision

The complete narration has a coherent hook → business map → segment evidence → memory mechanism → bounded price model → capacity/quality limits → risk → update → callback. It correctly names Samsung Electronics, the consolidated scope, operating profit, periods, combined MX/NW, the broader DS perimeter, hypothetical assumptions and non-investment-advice boundary. No further P1 numerical or causal overstatement was identified in the narration snapshot. **Fix s09 before TTS; retain the distinctions already present.** P2 suggestions improve precision and evidence strength. This decision is limited to prose/facts and does not approve unseen implementation, timing, media, sound or artwork.

## Source byte fingerprints

These identify bytes fetched into memory; they are not a claim that original PDFs were archived locally.

| ID | Bytes | SHA-256 |
| --- | ---: | --- |
| A | 1,859,219 | `79ebff77d3484d1dd0fa3ed1b33c2089a2088ddb192f757575ffb6abf7f3b2ed` |
| B | 1,453,824 | `533412fef907b699c3ce52e060a5717c25acbbc598de5a001b3a0dc9577a3574` |
| C | 464,630 | `f4abca54b383dc21408fbc806e1a164d31bec81e807c96994aebd3ec0b545a01` |
| D | 3,189,361 | `33140e1501207e19741efa7220b9cd39a4f68ba288854b526ab26a6a17e1db83` |
| E | 2,373,240 | `3d6e2e12d3a28376ad93833b01429d3bb1bd306eadb866c890f463ec116b0325` |
| F | 2,043,086 | `f3b09471a839eee5b0360ef9ecf9cd62ec75910174758a13a86562975fc7e241` |
