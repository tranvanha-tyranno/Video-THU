import {clamp, smooth} from './types';

const gold = '#f3cd5e', coral = '#e68170', teal = '#6aab9a', cream = '#f4eddb', ink = '#10243e';
const ease = (p: number, a: number, b: number) => smooth((p - a) / (b - a));
const words = (x: number, y: number, value: string, size = 34, fill = cream) => <text x={x} y={y} fontSize={size} fill={fill} stroke={ink} strokeWidth={3.5} paintOrder="stroke" textAnchor="middle" fontFamily="UpgradeBody" fontWeight={700}>{value}</text>;
function Token({x, y, color = gold}: {x: number; y: number; color?: string}) {
  return <g transform={`translate(${x} ${y})`}><circle r={23} fill={color} stroke={ink} strokeWidth={4}/><circle r={15} fill="none" stroke={ink} strokeWidth={2}/><path d="M-6 0H6M0-6V6" stroke={ink} strokeWidth={3}/></g>;
}
function Building({x, y, progress = 1}: {x: number; y: number; progress?: number}) {
  return <g transform={`translate(${x} ${y})`} stroke={cream} strokeWidth={4} strokeLinejoin="round">
    <path d="M-15 0h260" strokeWidth={7}/>
    {[0,1,2].map(floor => {
      const up = ease(progress, floor * 0.22, floor * 0.22 + 0.2);
      return <g key={floor} opacity={up} transform={`translate(0 ${-floor * 75 - 75 - 30 * (1 - up)})`}>
        <path d="M0 0h230v75H0Z" fill={floor === 1 ? teal : ink}/>
        {[25,95,165].map(left => <rect key={left} x={left} y={18} width={40} height={37} fill={gold} strokeWidth={2}/>)}
      </g>;
    })}
  </g>;
}

/** Action-led processes, with real changes in obligations, cash location and WIP. */
export function Mechanism({kind, p, secondDialogue = false}: {kind: string; p: number; secondDialogue?: boolean}) {
  if (kind === 'capital' || kind === 'obligation') {
    const build = ease(p, 0.05, 0.85);
    const lower = ease(p, 0.28, 0.61);
    const beamY = 145 + 105 * lower;
    const allocation = ease(p, 0.42, 0.84);
    return <g>
      <g stroke={cream} strokeWidth={4} strokeLinejoin="round" fill="none">
        <path d="M980 95v355m-17 0h50M790 95h410m-410-15h410" stroke={gold} strokeWidth={7}/>
        <path d="m800 80 180-65 210 65m-210-65v80" stroke={gold}/>
        {[0,1,2,3,4,5,6].map(i => <path key={i} d={`m970 ${105 + i * 47} 20 43h-20l20-43`} strokeWidth={2}/>)}
        <path d={`M855 96V${beamY - 20}m-40 20 40-20 40 20`} strokeWidth={3}/>
        <rect x={790} y={beamY} width={130} height={12} fill={gold} stroke={ink}/>
      </g>
      <Building x={660} y={460} progress={build}/>
      <g opacity={ease(p, 0.1, 0.2)}>
        <path d="M160 170h260v235H160Z" fill={cream} stroke={gold} strokeWidth={4}/>
        {words(290, 215, kind === 'capital' ? 'CHI PHÍ VAY' : 'TIỀN NHẬN TRƯỚC', 26, ink)}
        {[0,1,2,3].map(i => <path key={i} d={`M195 ${250 + i * 33}h${155 * clamp(allocation * 4 - i)}`} stroke={teal} strokeWidth={12}/>)}
      </g>
      <path d="M440 315Q550 185 660 315" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - allocation} stroke={gold} strokeWidth={6} fill="none"/>
      {allocation > 0 && allocation < 1 && <Token x={440 + 220 * allocation} y={315 - 80 * Math.sin(allocation * Math.PI)}/>}
      {words(770, 555, kind === 'capital' ? 'CHI PHÍ ĐI VÀO GIÁ TRỊ TÀI SẢN' : 'NHẬN TIỀN RỒI · CÔNG TRÌNH VẪN PHẢI GIAO', 32)}
      {kind === 'capital' && <g opacity={ease(p, 0.47, 0.55)}>{words(1220, 280, '≈ 1.153 TỶ', 46, gold)}{words(1220, 335, 'ĐƯỢC VỐN HÓA', 27, cream)}</g>}
    </g>;
  }
  if (kind === 'two-clocks' || kind === 'timing' || kind === 'calendar' || kind === 'opening' || kind === 'dialogue') {
    const slip = ease(p, 0.38, 0.78);
    const incomingX = 550 + 520 * slip;
    const due = 850;
    return <g>
      <path d="M170 210H1330M170 410H1330" stroke={cream} strokeWidth={4}/>
      {[0,1,2,3,4,5,6,7].map(i => <path key={i} d={`M${190 + i * 155} 195v30m0 170v30`} stroke={cream} strokeWidth={2} opacity={0.4}/>)}
      {words(390, 120, kind === 'timing' ? 'THÁNG SÁU: CHI PHÍ' : 'LỊCH THU TIỀN', 35, teal)}
      {words(400, 510, kind === 'timing' ? 'THÁNG BẢY: THANH TOÁN' : 'LỊCH TRẢ LÃI / GỐC', 35, coral)}
      <g opacity={1 - slip * 0.75}><circle cx={550} cy={210} r={34} stroke={teal} strokeWidth={3} fill="none" strokeDasharray="7 5"/></g>
      <path d={`M550 210H${incomingX}`} stroke={teal} strokeWidth={12}/>
      <Token x={incomingX} y={210} color={teal}/>
      <path d={`M${due} 155V450`} stroke={coral} strokeWidth={4} strokeDasharray="9 8"/>
      <circle cx={due} cy={410} r={28} fill={coral}/>
      {words(due + 15, 470, 'HẠN TRẢ', 27, coral)}
      <g opacity={slip}>
        <path d={`M${due} 310H${Math.max(due, incomingX)}`} stroke={gold} strokeWidth={14}/>
        {words(1120, 280, secondDialogue ? 'VỐN MỚI?' : 'KHOẢNG LỆCH', 30, gold)}
        {words(1100, 158, 'TIỀN VỀ MUỘN', 28, teal)}
      </g>
      <g opacity={ease(p, 0.83, 0.98)}>{words(755, 595, kind === 'opening' ? 'GẦN 76 TỶ / NGÀY?' : secondDialogue ? 'ĐIỀU KIỆN VỐN MỚI CÓ GIỮ ĐƯỢC?' : 'HẠN TRẢ KHÔNG TỰ LÙI THEO TIỀN VỀ', 36, gold)}</g>
    </g>;
  }
  return null;
}
