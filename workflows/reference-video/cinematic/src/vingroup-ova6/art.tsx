import type {ReactNode} from 'react';

/** All icons are SVG <g> fragments, anchored at their upper-left corner.
 * `color` changes the main fill, while the shared navy outline is retained.
 * Intrinsic sizes: bank 240×210, house 180×190, factory 280×200,
 * person 64×120, paper 84×108, coin 48×48. Place inside an existing <svg>.
 */
export type IconProps = {x?: number; y?: number; scale?: number; color?: string};
export type CityMode = 'group' | 'borrow' | 'build' | 'deliver' | 'repay';
export type CitySceneProps = {progress: number; mode?: CityMode};

const ink = '#10243e';
const cream = '#f4eddb';
const yellow = '#f1c85b';
const coral = '#e68170';
const teal = '#6aab9a';
const sky = '#b4cadb';
const clamp = (value: number) => Math.max(0, Math.min(1, Number.isFinite(value) ? value : 0));
const phase = (value: number, start: number, end: number) => clamp((value - start) / (end - start));
const ease = (value: number) => value * value * (3 - 2 * value);
const mix = (a: number, b: number, t: number) => a + (b - a) * t;

function Drawing({x = 0, y = 0, scale = 1, children}: IconProps & {children: ReactNode}) {
  return <g transform={`translate(${x} ${y}) scale(${scale})`} stroke={ink} strokeWidth={4} strokeLinecap="round" strokeLinejoin="round">{children}</g>;
}

export function CoinIcon({color = yellow, ...props}: IconProps) {
  return <Drawing {...props}>
    <circle cx={24} cy={24} r={21} fill={color}/>
    <circle cx={24} cy={24} r={14} fill="none" strokeWidth={2}/>
    <path d="M21 15h6m-6 18h6M24 15v18" fill="none" strokeWidth={3}/>
    <path d="M10 19q2-6 7-8" stroke={cream} strokeWidth={3} fill="none"/>
  </Drawing>;
}

export function PaperIcon({color = cream, ...props}: IconProps) {
  return <Drawing {...props}>
    <path d="M7 3h49l21 22v79H7Z" fill={color}/>
    <path d="M56 3v23h21" fill={sky}/>
    <path d="M20 43h41M20 55h29M20 67h41" fill="none" strokeWidth={3}/>
    <path d="m21 87 7 6 14-15" stroke={teal} fill="none" strokeWidth={5}/>
    <path d="M51 91h12" fill="none" strokeWidth={2}/>
  </Drawing>;
}

export function PersonIcon({color = coral, ...props}: IconProps) {
  return <Drawing {...props}>
    <path d="m23 83-3 28H9m33-28 3 28h10" fill="none" strokeWidth={8}/>
    <path d="M18 47Q6 55 5 77m41-30q12 12 13 30" fill="none" stroke={ink} strokeWidth={7}/>
    <path d="M19 45q13-7 26 0l4 40H15Z" fill={color}/>
    <path d="M26 43v7q6 6 12 0v-7" fill={cream} strokeWidth={2}/>
    <ellipse cx={32} cy={25} rx={19} ry={21} fill={cream}/>
    <path d="M13 24Q7 1 31 3q23-2 21 23L41 15q-14 8-28 9" fill={ink} strokeWidth={2}/>
    <path d="M25 28v2m15-2v2m-13 9q5 3 10-1" fill="none" strokeWidth={2.5}/>
    <path d="M23 63h18" stroke={cream} strokeWidth={2}/>
  </Drawing>;
}

export function HouseIcon({color = coral, ...props}: IconProps) {
  return <Drawing {...props}>
    <path d="M25 76h132v104H25Z" fill={cream}/>
    <path d="M129 19h19v45h-19Z" fill={color}/>
    <path d="M9 79 90 12l81 67-13 15-68-55-68 55Z" fill={color}/>
    <path d="M13 183h156" strokeWidth={7}/>
    <rect x={78} y={118} width={37} height={62} rx={3} fill={teal}/>
    <circle cx={105} cy={151} r={2.5} fill={yellow} strokeWidth={1.5}/>
    <path d="M40 109h27v32H40Zm85 0h20v32h-20Z" fill={sky}/>
    <path d="M53 109v32m-13-16h27m68-16v32m-10-16h20" strokeWidth={2}/>
    <path d="M36 151h28m61 0h21" strokeWidth={2}/>
    <path d="M78 175h37" stroke={cream} strokeWidth={2}/>
    <path d="M82 74h16v21H82Z" fill={yellow}/>
  </Drawing>;
}

export function BankIcon({color = sky, ...props}: IconProps) {
  return <Drawing {...props}>
    <path d="M24 70h192v116H24Z" fill={color}/>
    <path d="M12 63 120 9l108 54v15H12Z" fill={cream}/>
    <circle cx={120} cy={49} r={17} fill={yellow}/>
    <path d="M115 40h10m-10 18h10m-5-18v18" fill="none" strokeWidth={2.5}/>
    {[39, 85, 139, 185].map((x) => <g key={x}>
      <path d={`M${x} 89h17v89h-17Z`} fill={cream}/>
      <path d={`M${x - 4} 87h25m-25 92h25`} strokeWidth={5}/>
      <path d={`M${x + 8} 98v68`} strokeWidth={1.5} opacity={0.35}/>
    </g>)}
    <path d="M108 119q12-17 24 0v60h-24Z" fill={ink}/>
    <path d="M120 126v44" stroke={cream} strokeWidth={2}/>
    <path d="M18 188h204v9H18ZM7 199h226v8H7Z" fill={cream}/>
    <path d="M35 103h159" fill="none" strokeWidth={2} opacity={0.3}/>
  </Drawing>;
}

export function FactoryIcon({color = teal, ...props}: IconProps) {
  return <Drawing {...props}>
    <path d="M210 16h29l8 97h-42Z" fill={sky}/>
    <path d="M208 27h33m-32 10h33" strokeWidth={2}/>
    <path d="M9 95 76 57v38l67-38v38l66-38v38h60v95H9Z" fill={color}/>
    <path d="M17 96 76 63m8 33 59-33m8 33 58-33" stroke={cream} strokeWidth={3}/>
    {[28, 82, 136].map((x) => <g key={x}>
      <rect x={x} y={115} width={37} height={30} rx={2} fill={sky}/>
      <path d={`M${x + 18} 115v30m-18-15h37`} strokeWidth={2}/>
    </g>)}
    <rect x={195} y={125} width={55} height={65} rx={3} fill={ink}/>
    <path d="M200 133h45m-45 9h45m-45 9h45" stroke={sky} strokeWidth={2}/>
    <path d="M8 192h264" strokeWidth={7}/>
    <path d="M28 165h137m-137 10h91" strokeWidth={2} opacity={0.4}/>
    <path d="m229 99-12 17h10l-5 14 16-19h-11l7-12" fill={yellow} strokeWidth={2}/>
  </Drawing>;
}

function Tree({x, y, scale = 1}: IconProps) {
  return <Drawing x={x} y={y} scale={scale}>
    <path d="M28 48v57m0-37L14 56m14 22 13-20" fill="none"/>
    <path d="M8 51Q-5 35 10 22 8 2 28 4q21-4 23 18 16 13 2 29-8 12-25 5-12 8-20-5" fill={teal}/>
    <path d="M17 37q8-9 19-6" fill="none" stroke={cream} strokeWidth={2}/>
  </Drawing>;
}

function Apartments({x, y, color = sky, floors = 4}: {x: number; y: number; color?: string; floors?: number}) {
  const height = floors * 43 + 34;
  return <Drawing x={x} y={y}>
    <rect x={0} y={0} width={122} height={height} rx={3} fill={cream}/>
    <path d={`M89 0h33v${height}H89Z`} fill={color}/>
    <path d="M-5 0h132v13H-5Z" fill={color}/>
    {Array.from({length: floors}, (_, row) => <g key={row}>
      {[15, 52, 97].map((left, col) => <g key={left}>
        <rect x={left} y={26 + row * 43} width={col === 2 ? 13 : 23} height={24} rx={1} fill={row === 1 && col === 0 ? yellow : sky} strokeWidth={2.5}/>
        <path d={`M${left - 3} ${54 + row * 43}h${col === 2 ? 19 : 29}`} strokeWidth={2}/>
      </g>)}
    </g>)}
    <path d={`M44 ${height}v-29h28v29`} fill={teal}/>
    <path d={`M58 ${height - 25}v25`} strokeWidth={2}/>
    <path d={`M-7 ${height + 3}h136`} strokeWidth={6}/>
  </Drawing>;
}

function ElectricCar({x, y, travel = 0}: {x: number; y: number; travel?: number}) {
  return <Drawing x={x} y={y}>
    <g transform="translate(167 0) scale(-1 1)">
    <ellipse cx={79} cy={64} rx={88} ry={10} fill={ink} stroke="none" opacity={0.1}/>
    <path d="m5 28 28-5L52 3h58l24 22 24 6q9 3 9 13v12H1V39q0-7 4-11" fill={coral}/>
    <path d="M43 24 57 9h24v16Zm45-15h19l18 17H88Z" fill={sky} strokeWidth={3}/>
    <path d="M82 29v22m-50-7h108m-47-10h10" fill="none" strokeWidth={2}/>
    <path d="M4 36h14v9H3m149-10h12v9h-12" fill={yellow} strokeWidth={2}/>
    {[36, 132].map((cx) => <g key={cx} transform={`translate(${cx} 55) rotate(${travel * 720})`}>
      <circle r={15} fill={ink}/><circle r={8} fill={cream} strokeWidth={2}/>
      <path d="M-6 0H6M0-6V6" strokeWidth={2}/>
    </g>)}
    <path d="m68 35-7 9h8l-4 7 14-12h-9l5-4" fill={cream} stroke="none"/>
    </g>
  </Drawing>;
}

function MoneyBundle({x, y, scale = 1}: IconProps) {
  return <Drawing x={x} y={y} scale={scale}>
    <path d="M0 7h64v32H0Z" fill={teal}/>
    <path d="M-3 0h64v31H-3Z" fill={teal}/>
    <path d="M3 6h52v19H3Z" fill="none" stroke={cream} strokeWidth={2}/>
    <path d="M23 0h13v39H23Z" fill={yellow} strokeWidth={2}/>
    <path d="M1 35h20m17 0h20" strokeWidth={2}/>
  </Drawing>;
}

function Key({x, y, scale = 1}: IconProps) {
  return <Drawing x={x} y={y} scale={scale}>
    <path d="M23 13h32v9h-8v9h-9v-9H23" fill={yellow} strokeWidth={3}/>
    <circle cx={14} cy={17} r={13} fill={yellow} strokeWidth={3}/>
    <circle cx={14} cy={17} r={5} fill={cream} strokeWidth={2}/>
  </Drawing>;
}

/** Pure, seekable artwork; no Remotion dependency, assets, SVG IDs, or clock.
 * `group` stages the complete cycle. Other modes stretch one action over 0..1.
 * All geography is illustrative, with no corporate marks or quantitative claims.
 */
export function CityScene({progress, mode = 'group'}: CitySceneProps) {
  const p = clamp(progress);
  const group = mode === 'group';
  const borrowing = mode === 'borrow' || group;
  const building = mode === 'build' || group;
  const delivering = mode === 'deliver' || group;
  const repaying = mode === 'repay' || group;
  const loan = group ? phase(p, 0, 0.24) : mode === 'borrow' ? p : 0;
  const build = group ? phase(p, 0.23, 0.58) : mode === 'build' ? p : 1;
  const delivery = group ? phase(p, 0.57, 0.81) : mode === 'deliver' ? p : 0;
  const repayment = group ? phase(p, 0.8, 1) : mode === 'repay' ? p : 0;
  const trolley = mix(1040, 901, ease(phase(build, 0, 0.22)));
  const beamY = mix(235, 339, ease(phase(build, 0.22, 0.65)));
  const hookY = beamY - 25 - 135 * ease(phase(build, 0.76, 1));
  const cableVisible = 1 - phase(build, 0.67, 0.76);
  const carTravel = delivering ? ease(phase(delivery, 0.05, 0.72)) : 0;
  const customerX = mix(767, 691, ease(phase(delivery, 0.45, 0.84)));
  const keyTravel = ease(phase(delivery, 0.6, 0.92));
  const loanTravel = ease(phase(loan, 0.23, 0.9));
  const repayTravel = ease(phase(repayment, 0.1, 0.82));
  const focus = (active: boolean) => group || active ? 1 : 0.55;

  return <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1500 700" width="100%" height="100%" role="img" aria-label={`Illustrative city: ${mode}`}>
    <title>{`Illustrative city — ${mode}`}</title>
    {/* Quiet sky leaves the upper strip available for parent composition. */}
    <path d="M0 0h1500v700H0Z" fill={cream}/>
    <circle cx={1237} cy={126} r={49} fill={yellow} opacity={0.55}/>
    <g fill={sky} opacity={0.25}>
      <path d="M0 372h54V270h52v102h38V240h77v132h30v-56h63v56h74v128H0Z"/>
      <path d="M338 400V299h66v101h30V220h72v180h24V277h73v123h48V261h49v139h64v100H338Z"/>
      <path d="M1062 400V252h67v148h32v-79h88v79h24V271h78v129h46V308h83v92h20v100h-438Z"/>
    </g>
    <g fill="none" stroke={ink} strokeWidth={3} strokeLinecap="round" opacity={0.16}>
      <path d="M95 158h91m-68-13h45m182-49h100m-66 14h36m606 68h77m-50-13h27"/>
      <path d="M780 126q12-12 24 0 12-12 24 0m-92 38q8-8 16 0 8-8 16 0"/>
    </g>
    <path d="M0 477q220-29 431 3t401-1 376 6 292-7v222H0Z" fill={teal} opacity={0.16}/>
    <path d="M0 512h1500v35H0Z" fill={cream} stroke={ink} strokeWidth={3}/>
    <path d="M0 547h1500v106H0Z" fill={sky}/>
    <path d="M0 548h1500M0 653h1500" stroke={ink} strokeWidth={4}/>
    <path d="M0 607h1500" stroke={cream} strokeWidth={5} strokeDasharray="34 26"/>
    <path d="M0 659h1500v41H0Z" fill={cream}/>
    <path d="M0 673h1500" stroke={ink} strokeWidth={2} opacity={0.16}/>
    {[49, 382, 770, 1096, 1446].map((x) => <path key={x} d={`M${x} 516v26m-8-5h16`} stroke={ink} strokeWidth={2} opacity={0.35}/>)}

    <g opacity={focus(mode === 'borrow' || mode === 'repay')}>
      <Tree x={69} y={408} scale={0.95}/>
      <BankIcon x={142} y={303}/>
      <path d="M243 512v33h46v-33" fill={cream} stroke={ink} strokeWidth={3}/>
      <PersonIcon x={111} y={450} scale={0.57} color={teal}/>
    </g>
    <g opacity={focus(mode === 'deliver')}>
      <Apartments x={431} y={261} floors={5} color={coral}/>
      <Apartments x={567} y={303} floors={4} color={teal}/>
      <HouseIcon x={652} y={369} scale={0.76} color={yellow}/>
      <Tree x={391} y={424} scale={0.84}/>
      <path d="M705 514v31h35v-31" fill={cream} stroke={ink} strokeWidth={3}/>
    </g>

    {/* Crane beam lands on the two upright columns before facade infill. */}
    <g opacity={focus(mode === 'build')} stroke={ink} strokeWidth={4} strokeLinejoin="round" strokeLinecap="round">
      <path d="M815 501h182v11H815Z" fill={cream}/>
      <path d="M824 349h13v150h-13Zm139 0h13v150h-13Z" fill={sky}/>
      <path d="M833 396h135v12H833Zm0 49h135v12H833Z" fill={cream}/>
      <path d="M844 459h108v38H844Z" fill={coral}/>
      <path d="M853 468h24v24h-24Zm44 0h24v29h-24Z" fill={sky} strokeWidth={2}/>
      <g opacity={ease(phase(build, 0.68, 0.93))}>
        <path d="M840 351h120v43H840Z" fill={coral}/>
        <path d="M852 361h29v25h-29Zm50 0h29v25h-29Z" fill={sky} strokeWidth={2}/>
        <path d="M839 409h120v34H839Z" fill={cream}/>
        <path d="M854 417h26v22h-26Zm48 0h27v22h-27Z" fill={sky} strokeWidth={2}/>
      </g>
      <path d="M1011 170h22v333h-22Z" fill={yellow}/>
      {Array.from({length: 8}, (_, i) => <path key={i} d={`m1012 ${182 + i * 39} 20 35h-20l20-35`} fill="none" strokeWidth={2}/>)}
      <path d="M796 169h328v17H796Z" fill={yellow}/>
      <path d="m803 169 16 17 16-17 16 17 16-17 16 17 16-17 16 17 16-17 16 17 16-17 16 17 16-17 16 17 16-17 16 17 16-17 16 17 16-17 16 17" fill="none" strokeWidth={2}/>
      <path d="m838 168 184-61 91 61m-91-61v63" fill="none" strokeWidth={3}/>
      <path d="M1082 185h38v35h-38Z" fill={sky}/>
      <path d="M1002 198h39v30h-39Z" fill={cream}/>
      <path d="M1010 205h22v15h-22Z" fill={sky} strokeWidth={2}/>
      <path d="M992 504h62" strokeWidth={8}/>
      <g opacity={building || build === 1 ? 1 : 0}>
        <path d={`M${trolley} 193V${hookY}`} fill="none" strokeWidth={3}/>
        <rect x={trolley - 12} y={185} width={24} height={10} rx={2} fill={ink}/>
        <path d={`M${trolley} ${hookY}q-12 16 1 17 8-2 5-9`} fill="none" strokeWidth={3}/>
        <path d={`M${trolley} ${hookY + 10} ${trolley - 52} ${beamY}M${trolley} ${hookY + 10} ${trolley + 52} ${beamY}`} fill="none" strokeWidth={2.5} opacity={cableVisible}/>
        <rect x={trolley - 77} y={beamY} width={154} height={11} rx={1} fill={yellow}/>
      </g>
      <path d="M797 491h-16l8-24Zm192 0h16l-8-24Z" fill={coral} strokeWidth={2}/>
      <path d="M777 494h24m185 0h23" strokeWidth={3}/>
    </g>

    <g opacity={focus(mode === 'deliver' || mode === 'group')}>
      <FactoryIcon x={1132} y={313}/>
      <path d="M1317 509v37h67v-37" fill={cream} stroke={ink} strokeWidth={3}/>
      <Tree x={1425} y={421} scale={0.9}/>
      <g stroke={ink} strokeWidth={3} strokeLinecap="round" strokeLinejoin="round">
        <path d="M1100 514v-51q0-12 12-12h13v38h-25" fill={teal}/>
        <path d="M1125 461q17 0 17 17v23q0 10-10 10-8 0-8-8v-14" fill="none"/>
        <path d="m1109 460-5 10h8l-5 9" stroke={yellow} strokeWidth={2} fill="none"/>
      </g>
    </g>
    <PersonIcon x={1026} y={445} scale={0.57} color={yellow}/>
    <g stroke={ink} strokeWidth={2} strokeLinejoin="round">
      <path d="M1034 456q9-14 18 0v4h-22v-4Z" fill={yellow}/>
      <path d="M1043 446v11" fill="none"/>
    </g>
    <PersonIcon x={delivering ? customerX : 748} y={450} scale={0.66} color={teal}/>
    <PersonIcon x={615} y={454} scale={0.6} color={coral}/>

    {/* The same physical road carries an unbranded electric vehicle. */}
    <ElectricCar x={mix(1240, 735, carTravel)} y={555 + 10 * Math.sin(carTravel * Math.PI)} travel={carTravel}/>

    {borrowing && <g>
      <g opacity={phase(loan, 0, 0.12) * (1 - phase(loan, 0.89, 1))}>
        <PaperIcon x={mix(262, 796, ease(phase(loan, 0, 0.53)))} y={375 - 65 * Math.sin(phase(loan, 0, 0.53) * Math.PI)} scale={0.53}/>
      </g>
      <g opacity={phase(loan, 0.2, 0.29) * (1 - phase(loan, 0.93, 1))}>
        <path d="M298 414Q530 237 823 422" fill="none" stroke={yellow} strokeWidth={8} strokeLinecap="round" pathLength={1} strokeDasharray="1" strokeDashoffset={1 - loanTravel} opacity={0.5}/>
        <MoneyBundle x={mix(294, 813, loanTravel)} y={mix(412, 436, loanTravel) - 125 * Math.sin(loanTravel * Math.PI)} scale={0.83}/>
      </g>
    </g>}

    {delivering && <g>
      {/* Keys move from the completed entrance into the customer's hand. */}
      <g opacity={phase(delivery, 0.56, 0.62)}>
        <Key x={mix(727, customerX + 37, keyTravel)} y={mix(473, 490, keyTravel) - 27 * Math.sin(keyTravel * Math.PI)} scale={0.62}/>
        <path d={`M${customerX + 33} 496q12 4 18-4`} fill="none" stroke={ink} strokeWidth={4} strokeLinecap="round" opacity={phase(delivery, 0.82, 0.94)}/>
      </g>
      <g opacity={phase(delivery, 0.91, 1)} stroke={ink} strokeWidth={2.5} fill="none" strokeLinecap="round">
        <path d="m705 394 9 9 16-21" stroke={teal} strokeWidth={5}/>
      </g>
    </g>}

    {repaying && <g>
      <g opacity={phase(repayment, 0, 0.12) * (1 - phase(repayment, 0.84, 0.98))}>
        <path d="M733 480Q503 324 270 446" stroke={yellow} strokeWidth={8} strokeLinecap="round" fill="none" pathLength={1} strokeDasharray="1" strokeDashoffset={1 - repayTravel} opacity={0.5}/>
        <MoneyBundle x={mix(725, 266, repayTravel)} y={mix(475, 437, repayTravel) - 106 * Math.sin(repayTravel * Math.PI)} scale={0.8}/>
      </g>
      {/* Receipt is attached to the bank, never presented as a data dashboard. */}
      <g opacity={ease(phase(repayment, 0.67, 0.88))}>
        <PaperIcon x={320} y={407} scale={0.62}/>
        <CoinIcon x={306} y={467} scale={0.67}/>
      </g>
    </g>}
    <g stroke={ink} strokeWidth={3} strokeLinecap="round" strokeLinejoin="round">
      <path d="M82 653v-94m0 6q0-15 15-15h12" fill="none"/>
      <path d="M102 547h21v11h-21Z" fill={yellow}/>
      <path d="M1383 653v-94m0 6q0-15 15-15h12" fill="none"/>
      <path d="M1403 547h21v11h-21Z" fill={yellow}/>
      <path d="M420 668h86m-77 0v-17h68v17m-61-15v-12m54 12v-12" fill={teal}/>
      <path d="M1162 669h87m-77 0v-17h68v17m-61-15v-12m54 12v-12" fill={teal}/>
    </g>
  </svg>;
}
