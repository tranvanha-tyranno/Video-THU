import type {ReactNode} from 'react';
import type {UpgradeScene} from './types';
import {clamp, smooth} from './types';
import {Mechanism} from './Mechanisms';

const gold = '#f3cd5e', teal = '#6aab9a', coral = '#e68170', sky = '#b4cadb';
const label = {fontFamily: 'UpgradeBody, sans-serif', fontWeight: 700};
type GraphicsProps = {scene: UpgradeScene; time: number; onMedia: boolean; compact?: boolean; document?: boolean};

/** Numbers here match the rounded spoken quantities in vingroup_upgrade_content.py.
 * No invented metrics, source-table substitutes or exact unspoken ledger totals.
 */
export function Graphics({scene, time, onMedia, compact = false, document = false}: GraphicsProps) {
  const local = time - scene.start;
  const p = clamp(local / scene.duration);
  const fg = onMedia ? '#f4eddb' : '#10243e';
  const reveal = (index: number) => {
    const cue = scene.cues[index];
    return smooth((time - (cue?.time ?? scene.start + index * 1.5)) / 0.65);
  };
  const text = (x: number, y: number, value: string, size = 42, color = fg, anchor: 'start' | 'middle' | 'end' = 'middle') => <text x={x} y={y} textAnchor={anchor} fill={color} stroke="none" fontSize={size} style={label}>{value}</text>;
  const arrow = (x: number, y: number, length: number, color = gold, direction = 1) => <g stroke={color} strokeWidth={9} strokeLinecap="round" fill="none"><path d={`M${x} ${y}h${direction * length}`}/><path d={`m${x + direction * length - direction * 19} ${y - 15}  ${direction * 19} 15 ${-direction * 19} 15`}/></g>;
  const calendar = (x: number, y: number, name: string, kind: 'in' | 'out', amount?: string) => <g>
    <path d={`M${x} ${y}h350v200h-350Z`} fill={onMedia ? '#10243eee' : '#f4eddb'} stroke={fg} strokeWidth={3}/>
    <path d={`M${x} ${y}h350v45h-350Z`} fill={kind === 'in' ? teal : coral}/>
    {text(x + 175, y + 32, name, 26, '#10243e')}
    {[0,1,2,3,4].map(i => <path key={i} d={`M${x + 48 + i * 61} ${y + 70}v95`} stroke={fg} opacity={0.18} strokeWidth={2}/>)}
    <path d={`M${x + 25} ${y + 110}h300m-300 40h300`} stroke={fg} opacity={0.18} strokeWidth={2}/>
    <circle cx={x + 78 + (kind === 'in' ? 122 : 0)} cy={y + 133} r={29} fill={kind === 'in' ? teal : coral}/>
    {amount && text(x + 175, y + 270, amount, 42)}
  </g>;
  let art: ReactNode;
  switch (scene.visual) {
    case 'real': case 'capital': case 'obligation': case 'two-clocks': case 'opening': case 'dialogue':
      art = <Mechanism kind={scene.visual === 'real' ? 'two-clocks' : scene.visual} p={p} secondDialogue={scene.id === 'u26'}/>; break;
    case 'expense':
      art = <g>
        <g opacity={reveal(1)}>{text(430, 210, '≈ 13.717 TỶ', 78, gold)}{text(430, 275, 'Lãi vay + phí phát hành', 32)}{text(810, 210, '÷', 80)}{text(1090, 210, '181', 90, sky)}{text(1090, 275, 'NGÀY', 32)}</g>
        <path d="M235 325H1270" stroke={fg} opacity={0.45} strokeWidth={2}/>
        <g opacity={reveal(2)}>{text(760, 448, '≈ 75,8 TỶ / NGÀY', 82, gold)}{text(760, 520, 'Bình quân 6 tháng đầu năm 2025', 30)}</g>
      </g>; break;
    case 'breakdown': {
      const width = 1060 * reveal(0);
      art = <g>
        {text(700, 100, 'TÁCH ĐÚNG HAI PHẦN', 34)}
        <path d={`M180 160h${width * 0.9223}v95H180Z`} fill={gold}/>
        <path d={`M${180 + width * 0.9223} 160h${width * 0.0777}v95h-${width * 0.0777}Z`} fill={coral}/>
        <g opacity={reveal(0)}>{text(590, 225, '≈ 12.650 TỶ', 55, '#10243e')}{text(600, 320, 'Riêng lãi vay', 32)}</g>
        <g opacity={reveal(1)}>{text(1200, 325, '> 1.000 TỶ', 35, coral)}{text(1200, 375, 'Phí phát hành', 27)}</g>
        <g opacity={reveal(2)}>{text(710, 492, '≈ 69,9 TỶ / NGÀY', 72, gold)}</g>
      </g>; break;
    }
    case 'paid':
      art = <g opacity={reveal(0)}>{text(760, 150, 'TIỀN LÃI ĐÃ THANH TOÁN', 35)}{text(760, 265, '≈ 12.085 TỶ', 86, teal)}<g opacity={reveal(1)}>{text(760, 400, '≈ 66,8 TỶ / NGÀY', 72, gold)}</g>{text(760, 505, 'Tiền đã ra · khác phạm vi và thời điểm ghi chi phí', 29)}</g>; break;
    case 'calendar': case 'timing':
      art = <g>
        {calendar(235, 150, scene.visual === 'timing' ? 'THÁNG SÁU · GHI CHI PHÍ' : 'LỊCH THU TIỀN', 'in')}
        <g opacity={reveal(1)}>{calendar(950, 150, scene.visual === 'timing' ? 'THÁNG BẢY · TRẢ TIỀN' : 'LỊCH NGHĨA VỤ', 'out')}</g>
        <g opacity={reveal(2)}>{arrow(620, 255, 275 * smooth(p * 2))}{text(770, 485, 'HAI LỊCH CÓ THỂ KHÔNG TRÙNG', 42, gold)}</g>
      </g>; break;
    case 'funding':
      art = <g>
        {text(230, 295, 'NGUỒN VỐN', 32)}{text(1270, 295, 'DOANH NGHIỆP', 32)}
        <g opacity={reveal(0)}>{arrow(420, 170, 640 * reveal(0), teal)}{text(750, 120, 'VAY MỚI ≈ 130.467 TỶ', 48, teal)}</g>
        <g opacity={reveal(1)}>{arrow(1060, 365, 640 * reveal(1), coral, -1)}{text(750, 435, 'TRẢ GỐC ≈ 78.158 TỶ', 48, coral)}</g>
        <g opacity={reveal(2)}>{text(750, 550, 'CHÊNH HAI DÒNG: +52.309 TỶ', 54, gold)}</g>
        {[0,1,2].map(i => {
          const t = clamp((p - 0.1 - i * 0.08) / 0.3);
          const out = clamp((p - 0.52 - i * 0.06) / 0.3);
          return <g key={i}>
            {t > 0 && t < 1 && <circle cx={420 + 640 * t} cy={170} r={22} fill={gold} stroke={teal} strokeWidth={4}/>}
            {out > 0 && out < 1 && <circle cx={1060 - 640 * out} cy={365} r={22} fill={gold} stroke={coral} strokeWidth={4}/>}
          </g>;
        })}
      </g>; break;
    case 'bridge': {
      const heights = [0.42582, 1.13331, 0.20297, 0.74201, 0.7476, 0.7476];
      const names = ['Đầu kỳ', 'Kinh doanh', 'Đầu tư', 'Tài chính', 'Tỷ giá', 'Cuối kỳ'];
      art = <g>{names.map((name, i) => {
        const x = 125 + i * 225;
        const startHeight = i === 0 || i === 5 ? 0 : heights[i - 1];
        const endHeight = heights[i];
        const y1 = 440 - startHeight * 275, y2 = 440 - endHeight * 275;
        return <g key={name} opacity={reveal(i)}>
          <rect x={x} y={Math.min(y1, y2)} width={130} height={Math.max(3, Math.abs(y1 - y2) * smooth((local + 0.1) / 1.5))} fill={i === 2 ? coral : i === 5 ? gold : i === 0 ? sky : teal}/>
          {i < 5 && <path d={`M${x + 130} ${y2}h95`} stroke={fg} strokeDasharray="5 7" opacity={0.4}/>}
          {text(x + 65, 510, name, 27)}
          {(i === 0 || i === 5) && text(x + 65, y2 - 25, i === 0 ? '≈42.600' : '≈74.800', 36, i === 5 ? gold : fg)}
        </g>;
      })}{text(760, 580, 'Tiền và tương đương tiền · tỷ đồng · số đọc làm tròn', 25)}</g>; break;
    }
    case 'turn':
      art = <g><path d="M180 350H1370" stroke={fg} opacity={0.5} strokeWidth={3}/><g opacity={reveal(0)}>{text(420, 110, 'HOẠT ĐỘNG KINH DOANH THUẦN', 27)}<path d={`M300 350h240v${90 * reveal(0)}H300Z`} fill={coral}/>{text(420, 510, '≈ −9.006 TỶ', 55, coral)}</g><g opacity={reveal(2)}>{text(1120, 110, 'LỢI NHUẬN KHÁC', 30)}<path d={`M1000 350h240v${-200 * reveal(2)}h-240Z`} fill={gold}/>{text(1120, 510, '> 20.000 TỶ', 55, gold)}</g>{text(760, 605, 'ĐIỀU GÌ TẠO RA PHẦN CHÊNH?', 40)}</g>; break;
    case 'profit': case 'support': case 'cfo': case 'investment': case 'working': {
      const values: Record<string, [string, string, string]> = {
        profit: ['≈ 4.540 TỶ', 'LỢI NHUẬN SAU THUẾ', 'Lãi vay đã tham gia tính kết quả'],
        support: ['> 23.000 TỶ', 'THU NHẬP TỪ TÀI TRỢ', 'Nguồn lợi nhuận khác tiền khách mua xe'],
        capital: ['≈ 1.153 TỶ', 'CHI PHÍ ĐI VAY VỐN HÓA', 'Đi vào giá trị tài sản đang hình thành'],
        cfo: ['≈ +70.749 TỶ', 'DÒNG TIỀN KINH DOANH THUẦN', 'Đã trừ lãi vay thực trả và thuế đã nộp'],
        investment: ['≈ −93.000 TỶ', 'DÒNG TIỀN ĐẦU TƯ THUẦN', 'Gồm nhiều hoạt động đầu tư'],
        working: ['> 65.000 TỶ', 'TĂNG CÁC KHOẢN PHẢI TRẢ', 'Biến động vốn lưu động làm thay đổi tiền thuần'],
      };
      const [value, name, note] = values[scene.visual];
      art = <g opacity={reveal(0)}>{text(760, 150, name, 38)}<g opacity={reveal(1)}>{text(760, 305, value, 100, scene.visual === 'investment' ? coral : gold)}</g><path d="M370 365H1150" stroke={fg} opacity={0.4} strokeWidth={2}/><g opacity={reveal(2)}>{text(760, 450, note, 33)}</g></g>; break;
    }
    case 'sources': case 'recap': case 'liabilities': {
      const names = scene.visual === 'sources' ? ['BÁN HÀNG', 'NGUỒN HỖ TRỢ'] : scene.visual === 'recap' ? ['KINH DOANH', 'ĐẦU TƯ', 'TÀI CHÍNH'] : ['NGƯỜI MUA', 'NHÀ CUNG CẤP', 'KHOẢN VAY'];
      art = <g>
        <path d="M650 320h230v170H650Z" fill="none" stroke={fg} strokeWidth={5}/>
        <path d={`M654 485h222v${-100 * smooth(p)}H654Z`} fill={teal} opacity={0.7}/>
        {text(765, 550, scene.visual === 'liabilities' ? 'CÁC NGHĨA VỤ KHÁC NHAU' : scene.visual === 'sources' ? 'NGUỒN LỢI NHUẬN ≠ LỊCH NHẬN TIỀN' : 'TIỀN VÀ TƯƠNG ĐƯƠNG TIỀN', 32)}
        {names.map((name, i) => {
          const x = names.length === 2 ? 300 + i * 900 : 265 + i * 500;
          const t = reveal(i);
          const move = clamp((p - i * 0.18) / 0.4);
          return <g key={name} opacity={t}>
            <path d={`M${x - 65} 100h130v100h-130Z`} fill={i === 1 ? coral : gold} stroke={fg} strokeWidth={3}/>
            <path d={`M${x - 40} 128h80m-80 24h60m-60 24h80`} stroke="#10243e" strokeWidth={4}/>
            {text(x, 265, name, 28)}
            <path d={scene.visual === 'recap' && i === 1 ? `M765 385Q${x} 360 ${x} 285` : `M${x} 285Q${x} 360 765 385`} fill="none" stroke={i === 1 ? coral : teal} strokeWidth={5} pathLength={1} strokeDasharray={1} strokeDashoffset={1 - t}/>
            {move > 0 && move < 1 && <circle cx={scene.visual === 'recap' && i === 1 ? 765 + (x - 765) * move : x + (765 - x) * move} cy={scene.visual === 'recap' && i === 1 ? 385 - 100 * move : 285 + 100 * move} r={19} fill={gold}/>}
          </g>;
        })}
      </g>; break;
    }
    case 'current':
      art = <g>
        {text(350, 190, '6 THÁNG ĐẦU 2025', 44, sky)}{text(1130, 190, 'QUÝ III / 2026', 44, gold)}
        <path d="M290 300H1220" stroke={fg} strokeWidth={5}/>
        <circle cx={350 + 780 * smooth(p)} cy={300} r={25} fill={gold}/>
        <path d="M350 260v80M1130 260v80" stroke={fg} strokeWidth={4}/>
        <g opacity={reveal(2)}>{text(760, 435, 'ĐỌC LẠI KỲ · CHỈ TIÊU · TÌNH TRẠNG SOÁT XÉT', 35)}</g>
      </g>; break;
    case 'three': {
      const phrases: Record<string, string[]> = {
        obligation: ['NHẬN TIỀN', 'GIAO CÔNG TRÌNH', 'THANH TOÁN HÓA ĐƠN'],
        sources: ['KHÁCH HÀNG', 'NGUỒN HỖ TRỢ', 'TIỀN VỀ LÚC NÀO?'],
        liabilities: ['NGƯỜI MUA TRẢ TRƯỚC', 'NHÀ CUNG CẤP', 'KHOẢN VAY'],
        dialogue: ['TIỀN VỀ', 'NGHĨA VỤ ĐẾN', 'KHOẢNG ĐỆM CÒN ĐỦ?'],
        recap: ['TIỀN KINH DOANH +', 'ĐẦU TƯ −', 'TÀI CHÍNH +'],
        three: ['DÒNG NÀO, KỲ NÀO?', 'LỢI NHUẬN VÀ TIỀN TỪ ĐÂU?', 'TIỀN VỀ CÓ KỊP HẠN?'],
        current: ['KỲ PHÂN TÍCH', 'BÁO CÁO MỚI', 'ĐỌC LẠI TÊN CHỈ TIÊU'],
      };
      art = <g>{phrases[scene.visual].map((phrase, i) => <g key={phrase} opacity={reveal(i)}>
        <circle cx={220} cy={155 + i * 155} r={17} fill={i === 1 ? coral : gold}/>
        {i < 2 && <path d={`M220 ${185 + i * 155}v95`} stroke={fg} opacity={0.4} strokeWidth={3}/>}
        {text(285, 173 + i * 155, phrase, 43, fg, 'start')}
      </g>)}</g>; break;
    }
    default: return null;
  }
  const size = document ? scene.visual === 'support' ? {left: 130, top: 285, width: 800, height: 342} : {left: 330, top: 190, width: 1250, height: 440} : compact ? {left: 730, top: 330, width: 1040, height: 445} : {left: 240, top: 220, width: 1500, height: 640};
  return <svg viewBox="0 0 1500 640" style={{position: 'absolute', ...size, overflow: 'visible'}} aria-label={scene.focus}>{art}</svg>;
}

