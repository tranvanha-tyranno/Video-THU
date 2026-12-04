from pathlib import Path
from datetime import date
import hashlib, json

ROOT = Path(__file__).resolve().parent
sources = json.loads((ROOT / 'sources.json').read_text(encoding='utf-8'))
by_id = {s['id']: s for s in sources}
periods = {
    '6M2025-reviewed': ('2025-01-01', '2025-06-30', 'reviewed; EY conclusion dated 2025-08-29'),
    '6M2025-Q2-unreviewed': ('2025-01-01', '2025-06-30', 'quarterly management filing; dated 2025-07-30; not the reviewed version'),
    'FY2025-audited': ('2025-01-01', '2025-12-31', 'audited; EY opinion dated 2026-03-25'),
    '9M2026-consolidated': ('2026-01-01', '2026-09-30', 'quarterly management filing dated 2026-10-30; no independent audit/review report in this filing'),
}
for s in sources:
    s['period_start'], s['period_end'], s['assurance'] = periods[s['id']]
    s['downloaded_on'] = '2026-11-23'
    s['listing_url'] = 'https://www.vingroup.net/quan-he-co-dong/bao-cao-tai-chinh/' + ('2026' if s['id'].startswith('9M') else '2025')
    assert hashlib.sha256((ROOT/s['file']).read_bytes()).hexdigest() == s['sha256']

claims = []
def add(cid, label, value, source, page, printed, note='', unit='million VND', kind='flow'):
    s = by_id[source]
    claims.append(dict(id=cid, label=label, value=value, unit=unit, kind=kind,
        consolidated=True, period_start=s['period_start'], period_end=s['period_end'],
        source_id=source, source_url=s['url'], sha256=s['sha256'], pdf_file=s['file'],
        pdf_page_1based=page, printed_page=printed, note=note,
        verification='visually checked against source scan; OCR is supporting extraction only'))

R='6M2025-reviewed'
for cid,label,value,page,printed,note,kind in [
 ('interest_only','Chi phí lãi vay',12650399,83,80,'Note 32; excludes separately listed issuance costs.','expense'),
 ('issuance_costs','Chi phí phát hành',1066159,83,80,'Note 32.','expense'),
 ('interest_plus_issuance','Chi phí lãi vay và chi phí phát hành',13716558,13,10,'Income statement code 23; also cash-flow adjustment code 06 on PDF p15. Not cash paid.','expense'),
 ('cash_interest','Tiền lãi vay đã trả',-12085142,15,12,'Cash-flow code 14.','cash_outflow'),
 ('capitalized_borrowing','Chi phí đi vay được vốn hóa',1153,51,48,'Note 17; rounded disclosure in billion VND, not million. Capitalization rate for general borrowings 11.67%/year.','capitalized_cost'),
 ('finance_costs','Chi phí tài chính',19520736,83,80,'Note 32; broader than interest and issuance.','expense'),
 ('profit_after_tax','Lợi nhuận sau thuế TNDN',4539802,13,10,'Income-statement code 60; consolidated total, not parent attribution.','profit'),
 ('profit_parent','Lợi nhuận sau thuế của công ty mẹ',6037854,13,10,'Code 61; non-controlling interests have loss -1498052.','profit_attribution'),
 ('operating_result','Lỗ thuần từ hoạt động kinh doanh',-9005567,13,10,'Code 30; includes financial income/costs under this presentation; not CFO or EBIT.','profit'),
 ('other_profit','Lợi nhuận khác',20164490,13,10,'Code 40; relevant to interpreting total profit.','profit'),
 ('cfo','Lưu chuyển tiền thuần từ hoạt động kinh doanh',70748727,15,12,'Code 20.','cash_flow'),
 ('cfi','Lưu chuyển tiền thuần từ hoạt động đầu tư',-93033873,15,12,'Code 30; not just capex.','cash_flow'),
 ('cff','Lưu chuyển tiền thuần từ hoạt động tài chính',53903711,16,13,'Code 40; includes equity and other financing flows.','cash_flow'),
 ('borrowing_proceeds','Tiền thu từ đi vay',130466811,16,13,'Code 33; gross cash inflow, not outstanding debt or revenue.','cash_flow'),
 ('principal_repayment','Tiền trả nợ gốc vay',-78157850,16,13,'Code 34; principal, not interest.','cash_flow'),
 ('lease_principal','Tiền trả nợ gốc thuê tài chính',-85334,16,13,'Code 35; separate from loan principal.','cash_flow'),
 ('cash_change','Lưu chuyển tiền thuần trong kỳ',31618565,16,13,'Code 50; CFO + CFI + CFF.','cash_flow'),
 ('cash_begin','Tiền và tương đương tiền đầu kỳ',42582366,16,13,'Code 60; as at 2024-12-31.','stock'),
 ('fx_cash','Ảnh hưởng thay đổi tỷ giá quy đổi ngoại tệ',558894,16,13,'Code 61; 558894, not 558804.','reconciliation'),
 ('cash_end','Tiền và tương đương tiền cuối kỳ',74759825,16,13,'Code 70; as at 2025-06-30.','stock'),
 ('payables_change','Tăng các khoản phải trả',65255311,15,12,'Code 11 excludes interest payable and corporate income tax payable; working-capital contribution to CFO.','cash_flow_adjustment'),
 ('short_debt','Vay và nợ thuê tài chính ngắn hạn',122630037,11,8,'Balance sheet code 320; note 26.','stock'),
 ('long_debt','Vay và nợ thuê tài chính dài hạn',156309167,11,8,'Balance sheet code 338; note 26.','stock'),
 ('exchange_bond','Trái phiếu hoán đổi',3806580,11,8,'Separately presented code 339; note 27. Keep definition explicit if adding to debt.','stock'),
 ('liabilities','Nợ phải trả',799543551,11,8,'Balance-sheet code 300; includes trade payables, advances, taxes and other liabilities, not all interest-bearing loans.','stock'),
 ('customer_advances_short','Người mua trả tiền trước ngắn hạn',106640102,11,8,'Code 312; illustrates why total liabilities are not synonymous with bank/bond debt.','stock'),
]:
    add(cid,label,value,R,page,printed,note,'billion VND' if cid=='capitalized_borrowing' else 'million VND',kind)

for cid,label,value,page,printed in [
 ('q2_interest_combined','Chi phí lãi vay và phát hành trái phiếu',13835970,10,8),
 ('q2_cash_interest','Tiền lãi vay đã trả',-11484831,12,10),
 ('q2_cfo','Lưu chuyển tiền thuần từ hoạt động kinh doanh',44098175,12,10),
 ('q2_cfi','Lưu chuyển tiền thuần từ hoạt động đầu tư',-65814580,12,10),
]:
    add(cid,label,value,'6M2025-Q2-unreviewed',page,printed,'Earlier filing; do not mix with the reviewed report.')

for cid,label,value,page,printed in [
 ('fy_interest_combined','Chi phí lãi vay (bao gồm chi phí phát hành trong năm)',29159736,15,12),
 ('fy_cash_interest','Tiền lãi vay đã trả',-29368681,15,12),
 ('fy_cfo','Lưu chuyển tiền thuần từ hoạt động kinh doanh',69244889,15,12),
 ('fy_cfi','Lưu chuyển tiền thuần từ hoạt động đầu tư',-139928403,15,12),
]: add(cid,label,value,'FY2025-audited',page,printed,'FY2025 only; full year, not a six-month or present-day amount.')

for cid,label,value in [
 ('latest_borrowing_expense','Chi phí đi vay',28830387),
 ('latest_borrowing_paid','Chi phí đi vay đã trả',-26228111),
 ('latest_cfo','Lưu chuyển tiền thuần từ hoạt động kinh doanh',156529357),
 ('latest_cfi','Lưu chuyển tiền thuần từ hoạt động đầu tư',-325829749),
]: add(cid,label,value,'9M2026-consolidated',12,10,'Use exact 2026 borrowing-cost label; quarterly filing, not audited/reviewed. Cash paid visually reads 26,228,111, despite OCR 28,228,111.')

days=(date(2025,6,30)-date(2025,1,1)).days+1
derived=[
 dict(id='daily_interest_plus_issuance',value=13716558/1000/days,unit='billion VND/calendar day',formula='13,716,558 / 1000 / 181',inputs=['interest_plus_issuance'],meaning='Historical period average of recognized expense including issuance; not daily cash settlement.'),
 dict(id='daily_interest_only',value=12650399/1000/days,unit='billion VND/calendar day',formula='12,650,399 / 1000 / 181',inputs=['interest_only']),
 dict(id='daily_cash_interest',value=12085142/1000/days,unit='billion VND/calendar day',formula='12,085,142 / 1000 / 181',inputs=['cash_interest']),
 dict(id='loans_and_finance_leases',value=122630037+156309167,unit='million VND',formula='122,630,037 + 156,309,167',inputs=['short_debt','long_debt'],meaning='Explicit sum of balance-sheet loan/finance-lease lines; exchange bond separately disclosed.'),
]
assert 12650399+1066159==13716558
assert 70748727-93033873+53903711==31618565
assert 42582366+31618565+558894==74759825
payload=dict(as_of='2026-11-23',scope='Primary-source financial fact-check only; no script, narration or rendering',
    page_convention='PDF page is one-based file page, printed_page is page number on scan.',sources=sources,
    claims=claims,derived=derived,
    headline_verdict='75.78 billion/day is historical 6M2025 interest PLUS issuance expense, not cash interest paid. Cash interest paid average is 66.77 billion/day.',
    extraction_limitations=['All source PDFs lack a native text layer. PyMuPDF OCR has digit/order errors; visually verified claims override OCR.',
        'No claim of line-by-line verification of all report pages; only cited key pages were visually checked.',
        'No demonstrated full bridge between accrued expense, capitalized borrowing costs and cash settlement; do not infer the residual equals unpaid interest.',
        '2026 uses different borrowing-cost labels and restated comparative presentation; short update only, not an unadjusted trend assertion.'])
(ROOT/'claims.json').write_text(json.dumps(payload,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

lines=['# Vingroup: fact-check of the “75 tỷ/ngày” premise',
 '','Checked 2026-11-23. Primary corporate consolidated filings only. Research only; no script/narration/render.',
 '', '## Decision', '',
 '**Do not describe 75 billion/day as cash interest paid.** For 1 January–30 June 2025 (181 calendar days), the reviewed report supports:',
 '', '| Measure | Reported amount | Average billion VND/day |',
 '|---|---:|---:|',
 f'| Interest expense only | 12,650,399 million VND | {12650399/181000:.5f} |',
 f'| Issuance costs | 1,066,159 million VND | {1066159/181000:.5f} |',
 f'| Interest + issuance expense | 13,716,558 million VND | {13716558/181000:.5f} |',
 f'| Cash interest paid | 12,085,142 million VND | {12085142/181000:.5f} |',
 '', 'The closest reconstruction of the 75 headline is **75.78 billion/day of recognized interest AND issuance expense**, historically in 6M2025. An exact nearest-integer rounding is 76, so “khoảng 75” is a loose approximation. It is not a current daily payment schedule. Interest-only is 69.89 billion/day; cash-paid is 66.77 billion/day.',
 '', '## Source register', '']
for s in sources:
    lines += [f"- **{s['id']}**: {s['assurance']}. [{s['file']}]({s['url']}); {s['pages']} PDF pages. [Official listing]({s['listing_url']}). SHA-256: `{s['sha256']}`."]
lines += ['', '## Reviewed 6M2025 evidence', '',
 'All numbers below are **million VND**, except capitalized borrowing costs explicitly disclosed in **billion VND**. PDF/printed page numbers are distinguished.', '',
 '| ID / measure | Value | PDF / printed page | Interpretation |', '|---|---:|---|---|']
for c in claims:
    if c['source_id']==R:
        lines.append(f"| {c['id']}: {c['label']} | {c['value']:,} {c['unit']} | {c['pdf_page_1based']} / {c['printed_page']} | {c['note']} |")
lines += ['', '## Mechanism and arithmetic', '',
 '- Note 32: 12,650,399 + 1,066,159 = **13,716,558 million VND**. The two figures are different categories within the SAME reviewed report, not evidence of a 12,650-to-13,716 review adjustment.',
 '- Note 17, PDF 51 / printed 48: **1,153 billion VND** of borrowing costs capitalized for property and manufacturing projects. General-borrowing capitalization rate **11.67%/year**, not a group-wide debt interest rate. Note 3.10 (PDF 27 / printed 24) explains qualifying borrowing costs enter asset cost; other borrowing costs are expensed. Capitalization is not cash magically saved or debt forgiven. Do not add it to cash paid or assert a complete expense-to-cash bridge.',
 '- CFO + CFI + CFF: 70,748,727 − 93,033,873 + 53,903,711 = **31,618,565**.',
 '- Beginning cash + net flows + FX: 42,582,366 + 31,618,565 + **558,894** = **74,759,825**. FX is 558,894, not 558,804.',
 '- Gross new borrowing 130,466,811 and principal repayment 78,157,850 imply net loan cash inflow 52,308,961; lease principal 85,334 is separate. This does not identify which proceeds funded which use, or prove circular funding.',
 '- Positive CFO is not the same as profit. Working-capital timing matters: the payables adjustment alone contributes 65,255,311. Consolidated profit after tax is 4,539,802; parent-attributable profit is 6,037,854. Do not substitute parent profit for group total.',
 '- Short + long loans/finance leases = **278,939,204 million VND**. Separately presented exchange bonds are 3,806,580. Total liabilities **799,543,551 million VND** contain customer advances, suppliers, tax and other balances; do not call the whole amount interest-bearing debt. An expanded loan/lease-plus-exchange-bond definition would be 282,745,784, explicitly labeled.',
 '', '## Earlier Q2 filing versus reviewed filing', '',
 'The official July 30 Q2 filing is retained to prevent version mixing. PDF 10 / printed 8 shows combined interest/issuance 13,835,970; PDF 12 / printed 10 shows cash interest 11,484,831, CFO 44,098,175 and CFI −65,814,580 million VND. These differ from the August 29 reviewed statement. Prefer the reviewed figures for the historical explanation. No full review-adjustment attribution is established here. The 12,650,399 interest-only number is independently present in reviewed note 32; do not invent an adjustment explanation for it.',
 '', '## Short subsequent-period caveat', '',
 '**FY2025 audited**, PDF 15 / printed 12: recognized interest including issuance **29,159,736 million VND**; cash interest paid **29,368,681 million VND**; CFO **69,244,889**; CFI **−139,928,403**. EY audit opinion dated March 25, 2026 (PDF 8 / printed 5). These are 12-month totals.',
 '', '**9M2026 latest official quarterly consolidated filing available on the 2026 investor listing**, published October 30, 2026; PDF 12 / printed 10: “chi phí đi vay” **28,830,387 million VND**; “chi phí đi vay đã trả” **26,228,111 million VND**; CFO **156,529,357**; CFI **−325,829,749**. This filing has no independent review/audit report. Keep its broader borrowing-cost label, nine-month period and changed/restated comparative presentation explicit. It is enough to establish that the 6M2025 average is historical; it does not support calling 75 the latest daily burden.',
 '', '## Verification limits and reuse', '',
 'Original downloaded bytes and SHA-256 hashes are preserved. All four PDFs are image scans. Native PyMuPDF extraction was empty; `.txt` retains that result and `*-ocr/` holds OCR. Rendered page PNGs permit inspection. The claim values above were checked visually; OCR has material errors, notably 9M2026 cash-paid 26,228,111 misread as 28,228,111 and rotated text ordering. Full-report OCR does not mean every page was visually reviewed.',
 '', 'No solvency allegation, misconduct allegation, causal funding attribution, or investment recommendation follows from these numbers. No forecast of current/future daily interest is established. `claims.json` includes exact URLs, hashes, periods, units, page locations and computed averages.']
(ROOT/'FACTS.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print('Saved FACTS.md and claims.json;',len(claims),'claims; source hashes and cash arithmetic verified.')
