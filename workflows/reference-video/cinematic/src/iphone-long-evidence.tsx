import {useId} from 'react';
import {staticFile} from 'remotion';
import {box, cream, e, gold, ink, tr, word} from './hpg-complete/stage';

export type IPhoneEvidenceKind = 'revenue' | 'margin' | 'channel' | 'costs' | 'services';

export type IPhoneEvidenceProps = {
  kind: IPhoneEvidenceKind;
  frame: number;
  cues: number[];
};

// Bounds are x, y, width, height in the PyMuPDF page coordinate system.
type Bounds = readonly [number, number, number, number];
type Evidence = {
  page: '02' | '26' | '27';
  label: string;
  value: string;
  unit?: string;
  detail: string;
  context: Bounds;
  target: Bounds;
};

const grossMargin: Evidence = {
  page: '27',
  label: 'Lợi nhuận gộp toàn Apple',
  value: '233.602',
  unit: 'Triệu USD',
  detail: 'Tổng lợi nhuận gộp của Apple là 233.602 triệu đô la Mỹ.',
  context: [44, 37, 526, 181],
  target: [359, 131.1, 67, 12.2],
};

const evidence: Record<IPhoneEvidenceKind, Evidence> = {
  revenue: {
    page: '26',
    label: 'Doanh thu thuần iPhone',
    value: '254.098',
    unit: 'Triệu USD',
    detail: 'Doanh thu thuần iPhone là 254.098 triệu đô la Mỹ.',
    context: [44, 37, 526, 140],
    target: [267, 88.3, 61, 12],
  },
  margin: {
    page: '27',
    label: 'Biên lãi gộp nhóm sản phẩm',
    value: '39,3%',
    detail: 'Biên lãi gộp của cả nhóm sản phẩm Apple là 39,3 phần trăm.',
    context: [44, 37, 526, 181],
    target: [392.5, 170.6, 33.5, 12],
  },
  channel: {
    page: '02',
    label: 'Doanh thu qua kênh gián tiếp',
    value: '≈ 60%',
    unit: 'Tổng doanh thu thuần',
    detail: 'Khoảng 60 phần trăm tổng doanh thu thuần của Apple đến từ các kênh phân phối gián tiếp.',
    context: [44, 512, 526, 94],
    target: [47, 588.3, 370, 12],
  },
  costs: {
    page: '27',
    label: 'Tổng chi phí hoạt động',
    value: '75.539',
    unit: 'Triệu USD',
    detail: 'Tổng chi phí hoạt động của Apple là 75.539 triệu đô la Mỹ.',
    context: [44, 425, 526, 151],
    target: [267, 540.9, 54, 12.2],
  },
  services: {
    page: '27',
    label: 'Biên lãi gộp nhóm dịch vụ',
    value: '76,2%',
    detail: 'Biên lãi gộp của nhóm dịch vụ Apple là 76,2 phần trăm. Bảng ghi lợi nhuận gộp của nhóm là 93.943 triệu đô la Mỹ.',
    context: [44, 37, 526, 181],
    target: [392.5, 184.8, 33.5, 12],
  },
};

const PDF_WIDTH = 612;
const PDF_HEIGHT = 792;
const PAGE_X = 361;
const PAGE_Y = 82;
const PAGE_WIDTH = 550;
const PAGE_SCALE = PAGE_WIDTH / PDF_WIDTH;
const PAGE_HEIGHT = PDF_HEIGHT * PAGE_SCALE;
const PAGE_RIGHT = PAGE_X + PAGE_WIDTH;
const PANEL_X = 950;
const PANEL_Y = 444;
const PANEL_WIDTH = 894;
const PAPER = '#fffdf5';
const HIGHLIGHT = '#a53221';

function EvidenceOutline({target, opacity}: {target: Bounds; opacity: number}) {
  const [x, y, width, height] = target;
  return <rect x={x} y={y} width={width} height={height}
    fill="#ffbf49" fillOpacity={0.16} stroke={HIGHLIGHT} strokeWidth={1.65} opacity={opacity}/>;
}

/**
 * SVG group for the parent 1920×1080 SVG. Frame and cue values are scene-local
 * frames at 30 fps. Pass a second, later cue to costs for a gross-margin beat.
 */
export function IPhoneLongEvidence({kind, frame, cues}: IPhoneEvidenceProps) {
  const id = useId();
  const firstCue = cues[0] ?? 0;
  const secondCue = cues[1];
  const hasGrossMarginBeat = kind === 'costs' && secondCue !== undefined && secondCue > firstCue;
  const showsGrossMargin = hasGrossMarginBeat && frame < secondCue;
  const active = showsGrossMargin ? grossMargin : evidence[kind];
  const activeCue = hasGrossMarginBeat && !showsGrossMargin ? secondCue : firstCue;
  const focus = e(frame, activeCue, activeCue + 9);
  const reveal = e(frame, firstCue + 4, firstCue + 19);
  const offset = 18 * (1 - reveal);
  const source = staticFile(`evidence/apple-fy2026-p${active.page}.png`);
  const printedPage = Number(active.page);
  const sourceLabel = `Apple Form 10-K · Trang ${printedPage}`;
  const period = active.unit ? `Năm tài chính 2026 · ${active.unit}` : 'Năm tài chính 2026';
  const [, contextY, contextWidth, contextHeight] = active.context;
  const scale = PANEL_WIDTH / contextWidth;
  const panelHeight = contextHeight * scale;
  const targetCenter = active.target[1] + active.target[3] / 2;
  const pageTargetY = PAGE_Y + targetCenter * PAGE_SCALE;
  const panelTargetY = PANEL_Y + (targetCenter - contextY) * scale;

  return <g role="img" lang="vi" aria-labelledby={`${id}-title`} aria-describedby={`${id}-source`}>
    <title id={`${id}-title`}>{active.detail}</title>
    <desc id={`${id}-source`}>{`Năm tài chính 2026. Nguồn: Apple Form 10-K, trang in ${printedPage}.`}</desc>
    <g aria-hidden="true">
      <rect width="1920" height="1080" fill="#294f50"/>
      <path d="M0 876L1920 754V1080H0Z" fill="#214143"/>
      <path d="M0 876L1920 754" fill="none" stroke="#779195" strokeWidth="3" opacity={0.32}/>
      {box(PAGE_X + 12, PAGE_Y + 14, PAGE_WIDTH, PAGE_HEIGHT, '#193437', 2, 'none')}
      {box(PAGE_X - 3, PAGE_Y - 3, PAGE_WIDTH + 6, PAGE_HEIGHT + 6, PAPER, 2, ink, 3)}
      <g transform={`${tr(PAGE_X, PAGE_Y)} scale(${PAGE_SCALE})`}>
        <image href={source} width={PDF_WIDTH} height={PDF_HEIGHT}/>
        <EvidenceOutline target={active.target} opacity={focus}/>
      </g>

      {word(PANEL_X, 172, active.label, 56, cream, 'start')}
      <g opacity={reveal} transform={tr(offset, 0)}>
        {word(PANEL_X, 324, active.value, 152, gold, 'start')}
        {word(PANEL_X, 381, period, 36, cream, 'start', false)}

        <path d={`M${PAGE_RIGHT + 5 - offset} ${pageTargetY} H${PANEL_X - 21}
          V${panelTargetY} H${PANEL_X - 7}`} fill="none" stroke={gold} strokeWidth={3}
          strokeLinejoin="round" opacity={focus}/>
        {box(PANEL_X + 5, PANEL_Y + 8, PANEL_WIDTH + 14, panelHeight + 14, '#193437', 7, 'none')}
        {box(PANEL_X - 7, PANEL_Y - 7, PANEL_WIDTH + 14, panelHeight + 14, PAPER, 6, ink, 4)}
        <svg x={PANEL_X} y={PANEL_Y} width={PANEL_WIDTH} height={panelHeight}
          viewBox={active.context.join(' ')} overflow="hidden">
          <image href={source} width={PDF_WIDTH} height={PDF_HEIGHT}/>
          <EvidenceOutline target={active.target} opacity={focus}/>
        </svg>
      </g>
      {word(PANEL_X, 865, sourceLabel, 35, cream, 'start', false)}
    </g>
  </g>;
}

export default IPhoneLongEvidence;
