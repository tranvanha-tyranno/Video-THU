# r09 — editorial review of the new exact script

24/11/2026. Author/self-review by agent, **not an independent critic or user approval**. r08 remains rejected history. This is a complete new narration draft, not an instruction to reuse r07/r08 audio. Only the new content module and this review were authored in the production tree.

Script: `workflows/reference-video/vingroup_documentary_content.py`.
SHA-256 hiện tại: `63aa306bd3e59e14e16361e2ee6d17bde78cb4694973dd8abb249c65eaf73086`.

Read all 19 final spoken texts consecutively, including the source phrases, number readings, bridges and final CTA. Count: **1,408 Vietnamese whitespace tokens; 67–90 per unit**. Units n01–n19; chapters0–5. Target is 16:9 only, native OVA6 local voice with new takes, no paid API. At an assumed3.9–4.6 whitespace tokens/second, speech is roughly306–361s, before pauses; this is an estimate, not a measured5–6min runtime. Measure new takes; shorten wording if necessary rather than stretching or speeding audio. Under10min is a ceiling, not a target.

## Editorial decisions and exact scope

Central question: what does75.8 mean, where does the cash come from, and can it arrive before obligations fall due? The same illustrative apartment stays central: borrowing → buyer advance → material delivery/invoice → handover/remaining receivable → payment pressure → bridging loan. No fictional named customer or invented transaction at a named Vingroup project. No hypothetical monetary values competing with the actual report figures.

Only **8 distinct monetary headline values** are spoken:75.8/day;13,717 combined expense;12,650 interest expense;12,085 interest paid;over23,000 support income;70,749 CFO;about93,000 net investing outflow;53,904 total CFF. Rounded quantities are all tỷ VND. The181-day denominator is essential, not an extra financial headline. Profit is described as positive without another number. Fee expense is identified separately but not read numerically. Payables are explained without another number. Gross borrowing/repayment and beginning/end/FX are intentionally not read as additional figures.

The first unit names Vingroup, the historical half-year, the reviewed consolidated report/page and interest **plus issuance fees**. n02 puts one short financial caveat inside the story setup. No standalone minute of disclaimers. No new brand: only user-provided Cú Đèn is named. No logo intro/outro. CTA asks where the viewer got confused and invites further reading; no affiliate, basket or purchase CTA.

## Evidence checked against the original report

Read CLAIMS-R02 and opened the retained original `research/6M2025-reviewed.pdf`, SHA-256 **875a5d91d7b655f52725d062791c9e20def09e663f04517bae148e0ab038099f**. Its selected pages have no extractable text in the local read; rendered PDF pages13/15/16/83/84 to temporary images and visually read the relevant2025 columns. This is direct review of those5 pages, not all121 pages or an audit of the group. Official-source URL and version precedence remain in CLAIMS-R02. Do not substitute the earlier unreviewed Q2 filing or FY2025 numbers.

| Units | Original line / exact value | Spoken treatment / source named |
|---|---|---|
| n01/n03 | PDF13 / printed10, code23: **13.716.558 triệu VND** =13.716,558 tỷ; /181=75,782088… |13.717 tỷ rounded; **≈75,8 tỷ/ngày**. Hook says combined expenses and6T2025; n03 names page10. Original signed expense is an outflow/expense magnitude, never a cash receipt. |
| n04 | PDF83 / printed80, Note32: interest **12.650.399 triệu**; issuance expense **1.066.159 triệu** |Interest≈12.650 tỷ; identifies issuance expense separately, no second new spoken amount. Names note32/page80. Together the two original values reconcile to13.716.558. |
| n06 | PDF15 / printed12, code14: **(12.085.142) triệu** |Interest actually paid≈12.085 tỷ, names cash-flow report/page12. Does not call expense-minus-paid entirely unpaid debt, timing or capitalization. |
| n11 | PDF13 / printed10, code60: **4.539.802 triệu** |Consolidated PAT positive, with source/page. Does not use parent-attributable6.037.854, add interest back or assert all profit is from selling homes/cars. |
| n12 | PDF84 / printed81, Note34: support income **23.011.492 triệu**; footnote(i) |Over23.000 tỷ; **chiefly** non-refundable Chairman support to VinFast. Names note34/page81. Preserves distinction from total other income24.042.668 and other profit20.164.490. No assertion about settlement date, all one donor, current cash balance or a traced interest payment. |
| n13 | PDF15 / printed12, code20: **70.748.727 triệu** |CFO≈70.749 tỷ, already after paid interest/tax. Names cash-flow report/page12. |
| n13/n14 | Same page, code11: **65.255.311 triệu** increase in payables, excluding interest payable and corporate-income-tax payable |No new spoken amount; adjustment already inside CFO. No allegation that contractors were overdue or all payables equal customer advances. |
| n15 | Same page, code30: **(93.033.873) triệu** |Net investing outflow≈93.000 tỷ, page12 named. Its magnitude exceeds CFO; not all plant/home construction capex, not a traced funding need for a named site. |
| n16 | PDF16 / printed13: borrowing **130.466.811**, loan principal **(78.157.850)**; full CFF code40 **53.903.711 triệu** |First names two gross directions without their amounts; **then** says full financial net≈53.904 tỷ with page13. Does not substitute borrowing difference52.308.961 for CFF. Principal already included in financial net. |
| n18 | Recap of those same historical net cash-flow categories |Operating/financial net add, investing removes cash; no new amounts or claimed tracing of a particular đồng to a debt. |

All spoken page references mean **printed pages**, not PDF indices. Main should label both in the source crop. Exact original figures can be shown in the genuine source crop while VO reads round numbers; authored callout numbers should remain limited to the eight headlines. Keep source units triệu VND visible and use conversion rather than silently altering the scan. Use `≈`, not exact equality, in the average.

## Production handoff points that matter

1. **n16 needs a CFF crop, not merely the old loans crop.** The contractual `source='loans'` is a compatible key, not permission to display the old `+130.467 / −78.158` as its headline. First show the two original gross rows at their literal cues; at “năm mươi ba nghìn chín trăm lẻ bốn” show code40 **53.903.711** on printed13/PDF16. This row is below the old two-row crop. Main must create/widen the evidence window and box the CFF row. Do not add old gross-callout amounts to the VO or make a CFF-minus-principal equation.
2. **n13/n14:** n13 target is CFO70.748.727; when it mentions increased payables, switch focus to code11 on the same page; n14 owns that code11 crop. Keep the exclusion wording. A payable is a delayed outflow, not a bank transfer coming in.
3. **n11/n12:** suppress an automatic extra large4.540 callout if the shared renderer normally creates it; the original number may remain in its report crop. n12 shows the23.011.492 row before switching to the **full-width original footnote** at “Chú thích nói”. No coins transferred on recognized support. No formula support minus operating loss equals PAT.
4. **Story continuity:** n05–n10/n17 share one project, buyer, contractor, invoice and bank/lender role. n05 interest expense/payment is a time example; n07 explicitly returns to the project cash inflow. n08 goods arrive while cash stays and an invoice appears; n09 keys delivered but part remains receivable; n10 shifts collection without changing the due date. n17 is a **bridging loan to pay the contractor**, despite its generic `refinance` rendering kind. Do not invent an old bank debt being extinguished unless the story actually says so. New loan creates a new obligation.
5. **Assets:** `asset` filenames are provisional existing media selections. Photos establish actual entity context only; `build-c.mp4` and `handover.mp4` illustrate real actions with a generic-example label. No claim the footage records Vingroup's transactions. Avoid using the real project photograph as proof of shortage/arrears. No meaningless generic money-icon montage in place of these actions. Main/Franklin own final framing, replacement and real footage choices.
6. **No logos:** source crops exclude emblems/seals while retaining evidence; use inspected photo/video derivatives. Do not remove a creator watermark to reuse unsuitable media. Continuous supplied owl and meaningful pose changes remain required; these19 units specify literal pose phrases, not acceptance of any newly drawn character.

## Self-review of the exact full script

| Dimension | Decision and observation |
|---|---|
| Structure |Ready for production integration: n01 promises a specific investigation; n03–n06 resolve expense/payment; n07–n10 make liquidity timing tangible; n11–n16 check actual report categories; n17–n19 answer and apply. |
| Focus |Three deeper ideas: headline meaning, project obligations over time, funding sources. No detour into total liabilities, segment losses, capitalization rates, a detailed profit bridge or newer periods. |
| Evidence |All historical headlines map to the inspected original2025 column. Example is identified before its first transaction. Conditional example statements do not become allegations about the group. |
| Progression |Goods, keys, invoices and cash change status. “Profit is positive” leads to its source and then the cash report; investing outflow makes the financing question necessary. n14 prevents double-add, n16 prevents double-subtract. |
| Payoff |n18 directly answers where cash was added/removed and what75.8 measures before any CTA. n19 gives a practical question, not a solvency verdict. |
| Spoken naturalness |New mình–bạn/first-person prose, short actions and one apartment. Only8 amount values. Main should emphasize “cộng phí phát hành”, “đã trả”, “chủ yếu”, “đã nằm trong tổng”, “thuần” and “đúng ngày”. No claim to have heard a take yet. |

**Critical limits:** native duration, numeral pronunciation, voice identity/similarity and pauses remain unmeasured until new local takes. n13/n16 are at the upper80-token limit and contain the heaviest figures: allow a breath after the number and show one target at a time. The reader may still find these dense; if a spoken proof confirms that, shorten connective wording rather than deleting category boundaries. This self-review cannot replace the separately assigned reference/rejection audit or independent visual critic. It does not mark the unseen film approved.

Import/schema verification performed separately from this editorial judgment: exports present;19 sequential IDs; allowed kinds/source keys/assets; literal cues/pose phrases; provided pose basename existence;67–80 whitespace tokens per unit. No TTS, media generation, renderer change, old-script change, commit/push or publication in this writing task. The broader pipeline may require its own editorial-map artifact; this review is not a forged machine approval record for one.


## Narration freeze — explicit user correction

Applied only n08 opening and its literal cue: “Xe chở vật tư tới” → “Vật tư đã tới công trường”. The supplied clip shows workers handling concrete/material containers; no truck shot is required. Invoice/payable mechanism and every other scene remain identical in content. Re-import and exact before/after scene comparison passed; 19 units, 1,389 whitespace tokens, all cues literal. **Historical n08 freeze SHA-256: `e36117e371569556649e7acc21892c91663b40980b26b5bd0a581cc82f31e5c3`. Frozen for local OVA6 TTS at that revision. Do not change narration further without coordinating with main/user; runtime advice earlier in this review does not authorize silent wording changes after this freeze.** This pins the script for production; it is not approval of an unseen film.


## Freeze v2 — authorized page wording only

24/11/2026. User explicitly authorized only these two additions to prevent ASR merging “trang” with “trăm”. This does not establish that the earlier audio actually pronounced112/113.

| Unit | Before | After |
|---|---|---|
| n13 | Muốn theo tiền, mình mở lại **trang mười hai**, báo cáo lưu chuyển tiền tệ. | Muốn theo tiền, mình mở lại **trang số mười hai**, báo cáo lưu chuyển tiền tệ. |
| n16 | Sang **trang mười ba** của báo cáo dòng tiền: | Sang **trang số mười ba** của báo cáo dòng tiền: |

Previous module SHA-256: `e36117e371569556649e7acc21892c91663b40980b26b5bd0a581cc82f31e5c3`.

**Historical v2 frozen module SHA-256: `66b67ab9a1b91a2d2b978b59db25f562294a388ab2c1ffd1ae2549761ad66ed8`. Ready for n13/n16 takes v2 and a rebuilt timing plan. No further narration edits without coordination.**

Verified real import and exact scene comparison: only n13/n16 `text` changed, each by inserting “số ” once. All other scene dictionaries including n01 and n10, all cues/poses/titles/metadata, and TITLE/QUESTION/THESIS are unchanged. Every cue/pose phrase still occurs literally. n10 retains “chưa”; ASR “chờ” alone is not proof that audio lost the negation. Current total1,391 whitespace tokens; n13/n16 are81 each after the explicitly requested insertion. No trimming to offset those two words. Earlier counts describe their respective revisions.

No WAV, ASR, receipt, synthesis, timing or renderer file was modified by this edit. Archiving v1 takes, creating only n13/n16 v2 and updating timing remain main’s production steps; all other takes are to remain byte-identical. The preceding narration-audit concerns the v1 WAV hashes and cannot certify v2 takes until checked. This freeze is authorization to use the exact revised script for production, not approval of an unseen film.


## Freeze v3 — exact user-supplied introduction in n02 only

24/11/2026. The user adopted the supplied context and explicitly requested the fixed intro/disclaimer, without overriding no-logo,16:9 only, under10min or substantial balanced real media/native mechanisms. No B1 restart, approval checkpoint, publishing or ads is implied.

**Before n02 (73 whitespace tokens):**

> Mình là Cú Đèn. Căn hộ sắp theo dõi là ví dụ minh họa, không phải giao dịch cụ thể của Vingroup. Chủ đầu tư cần tiền xây, người mua muốn nhận nhà, nhà thầu cần được thanh toán. Mỗi bên có một ngày hẹn. Mình sẽ dùng câu chuyện ấy để đọc báo cáo, không đưa lời khuyên đầu tư. Bắt đầu từ khoản tiền dễ bị hiểu nhầm nhất: chi phí.

**After n02 (90 whitespace tokens):**

> Mình là Cú Đèn của Sự Thật Ẩn Giấu. Đây là thông tin được chúng tôi tổng hợp từ nhiều nguồn, chỗ nào chưa đúng bạn góp ý ở phần bình luận giúp mình nhé. Căn hộ trong câu chuyện là ví dụ minh họa, không phải giao dịch thực tế của Vingroup. Mỗi bên có một ngày hẹn; mình sẽ theo tiền và chi phí để hiểu những ngày hẹn ấy. Nội dung mang tính chia sẻ góc nhìn, không phải lời khuyên đầu tư. Mình bắt đầu nhé.

Verified the fixed introduction and financial disclaimer verbatim, with closing “Mình bắt đầu nhé.”. The apartment stays explicitly illustrative and not a specific Vingroup transaction. All three existing cues remain literal and unchanged: `ví dụ minh họa`, `Mỗi bên có một ngày hẹn`, `chi phí`; poses, title and other n02 metadata are unchanged. Before/after import comparison confirms every other scene dictionary, including n10/n13/n16, is identical. No audio or timing edits. Only n02 requires a new take and corresponding timing integration by main; previous n13/n16 v2 remain valid for their exact texts.

Previous module SHA-256: `66b67ab9a1b91a2d2b978b59db25f562294a388ab2c1ffd1ae2549761ad66ed8`.

**FROZEN v3 / ready for n02 synthesis: `63aa306bd3e59e14e16361e2ee6d17bde78cb4694973dd8abb249c65eaf73086`.** Total1,408 whitespace tokens,19 units; n02=90 (within the requested110 limit). Do not shorten it or any other frozen text without coordination. Actual duration remains to be measured after the replacement n02; no increase toward a10-minute quota is requested. This pins an explicitly requested text change, not approval of unseen visuals or voice.
