import React from 'react';
import {AbsoluteFill, Easing, Img, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {loadFont as slab} from '@remotion/google-fonts/RobotoSlab';
import {loadFont as mont} from '@remotion/google-fonts/Montserrat';
import {loadFont as lora} from '@remotion/google-fonts/Lora';
import {loadFont as bevn} from '@remotion/google-fonts/BeVietnamPro';
import {FPS, Khoa, N, So, Vat, dauO} from './kieu';
import trangTho from './trang.json';
import vatTho from './vat.json';
// Chi dung font co du dau tieng Viet. Them font: import nhu tren roi them vao bang nay.
const FONT: Record<string, string> = {
  RobotoSlab: slab('normal', {weights: ['700', '800'], subsets: ['latin', 'vietnamese']}).fontFamily,
  Montserrat: mont('normal', {weights: ['700', '800'], subsets: ['latin', 'vietnamese']}).fontFamily,
  Lora: lora('normal', {weights: ['700'], subsets: ['latin', 'vietnamese']}).fontFamily,
  BeVietnamPro: bevn('normal', {weights: ['700', '800'], subsets: ['latin', 'vietnamese']}).fontFamily,
};
export const DAU = FONT[N.chu.tieuDe] ?? FONT.RobotoSlab;
export const THAN = FONT[N.chu.than] ?? FONT.Montserrat;
export type KhoTrang = {w: number; h: number; doi: boolean; zMax: number};
export type HopVat = {x: number; y: number; w: number; h: number; cx: number; cy: number; r: number};
export const TRANG = trangTho as Record<string, KhoTrang>;
export const VAT = vatTho as Record<string, Record<string, HopVat>>;
export const nhe = Easing.bezier(0.45, 0, 0.15, 1);
export const kep = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
export const U = 2.5; // 1 don vi trang = 2,5 px khi ve; luon thu nho xuong nen chu net
export const anhTrang = (f: string) => staticFile('trang/' + f);
/** 1 ngay dau phach, giam nhanh ve 0. t = giay tinh tu dau phim */
export const nhipDap = (t: number) => { const p = ((t - N.nhac.lech) / (60 / N.nhac.bpm)) % 1; return Math.exp(-(p < 0 ? p + 1 : p) * 5); };
export const bat = (f: number, tu: number, fps: number) => spring({frame: f - tu, fps, config: {damping: 15, stiffness: 130, mass: 0.8}});

/** May quay luot tren trang: (x, y) la diem giua khung, z la do phong. children dung toa do trang x U */
export const MayQuay: React.FC<{khoa: Khoa[]; anh: string; nen: string; vaNen?: boolean; children?: React.ReactNode}> = ({khoa, anh, nen, vaNen, children}) => {
  const f = useCurrentFrame();
  const {width, height} = useVideoConfig();
  const t = f / FPS, kho = TRANG[anh] ?? {w: 760, h: 900, doi: false, zMax: 2};
  let i = 0;
  while (i < khoa.length - 2 && t > khoa[i + 1].t) i++;
  const a = khoa[i], b = khoa[Math.min(i + 1, khoa.length - 1)];
  const p = a.t === b.t ? 1 : interpolate(t, [a.t, b.t], [0, 1], {...kep, easing: nhe});
  const v = (k: 'x' | 'y' | 'z' | 'rx' | 'ry' | 'rz') => (a[k] ?? 0) + ((b[k] ?? 0) - (a[k] ?? 0)) * p;
  const x = v('x') * U, y = v('y') * U;
  return (
    <AbsoluteFill style={{background: nen, overflow: 'hidden', perspective: 2200}}>
      <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 40%, rgba(255,255,255,.16), rgba(0,0,0,.34) 100%)'}} />
      <div style={{position: 'absolute', width: kho.w * U, height: kho.h * U, transformOrigin: `${x}px ${y}px`, boxShadow: '0 60px 160px rgba(0,0,0,.5)',
        transform: `translate(${width / 2 - x}px, ${height / 2 - y}px) scale(${v('z') / U}) rotateX(${v('rx')}deg) rotateY(${v('ry')}deg) rotateZ(${v('rz')}deg)`}}>
        <Img src={anhTrang(vaNen ? `${anh}_nen.jpg` : `${anh}.jpg`)} style={{position: 'absolute', width: '100%', height: '100%'}} />
        {kho.doi ? <div style={{position: 'absolute', inset: 0, background: 'linear-gradient(90deg, transparent 44%, rgba(0,0,0,.05) 48%, rgba(0,0,0,.26) 50%, rgba(0,0,0,.05) 52%, transparent 56%)'}} /> : null}
        {children}
      </div>
    </AbsoluteFill>
  );
};

/** The so lieu lon: dung lai bang chu that vi chu trong anh trang phong to se mo */
export const SoLon: React.FC<So & {doc: boolean}> = ({so, duoi, mau, tu, den, ben, doc}) => {
  const f = useCurrentFrame(), a = Math.round(tu * FPS), b = Math.round(den * FPS);
  if (f < a || f > b + 9) return null;
  const p = bat(f, a, FPS), ra = interpolate(f, [b, b + 9], [0, 1], {...kep, easing: Easing.in(Easing.cubic)});
  const dai = Math.max(so.length * 0.62, duoi.length * 0.16), co = Math.min(doc ? 190 : 200, (doc ? 820 : 900) / dai);
  return (
    <div style={{position: 'absolute', ...(doc ? {left: 60, top: 230} : ben === 'trai' ? {left: 110, top: 150} : {right: 110, top: 150}), transform: `translateY(${(1 - p) * -70 - ra * 90}px)`, opacity: Math.min(1, p * 1.4) * (1 - ra),
      background: mau, color: 'white', padding: '24px 50px 34px', borderRadius: '4px 4px 34px 34px', boxShadow: '0 26px 60px rgba(0,0,0,.35)'}}>
      <div style={{fontFamily: THAN, fontWeight: 800, fontSize: co, lineHeight: 1.12, letterSpacing: -co / 40, whiteSpace: 'nowrap'}}>{so}</div>
      <div style={{fontFamily: DAU, fontWeight: 700, fontSize: 54, lineHeight: 1.25, whiteSpace: 'nowrap'}}>{duoi}</div>
    </div>
  );
};

export const PhuDe: React.FC<{doc: boolean; dai: number[]}> = ({doc, dai}) => {
  const t = useCurrentFrame() / FPS;
  const ket = dauO(N.canh.find((c) => c.loai === 'ket')?.o ?? 9999);
  for (let k = 0; k < N.loi.length; k++) {
    const {hien, tai} = N.loi[k], d = dai[k] ?? 2;
    if (tai >= ket || !hien.length || t < tai - 0.05 || t > Math.min(tai + d + 0.3, (N.loi[k + 1]?.tai ?? 9999) - 0.05)) continue;
    const n = hien.reduce((a, c) => a + c.length, 0);
    let a = tai, i = 0;
    for (; i < hien.length - 1; i++) { const x = (d * hien[i].length) / n; if (t < a + x) break; a += x; }
    const p = interpolate(t, [a - 0.05, a + 0.12], [0, 1], kep);
    return (
      // ban doc: chua le phai 130px va 25% day cho nut bam va mo ta cua TikTok
      <div style={{position: 'absolute', left: doc ? 60 : 0, right: doc ? 130 : 0, ...(doc ? {top: 1250} : {bottom: 70}), textAlign: 'center'}}>
        <span style={{display: 'inline-block', fontFamily: THAN, fontWeight: 800, fontSize: doc ? 62 : 58, textWrap: 'balance', lineHeight: 1.25, color: 'white', background: 'rgba(28,29,34,.88)', padding: '14px 34px 18px', borderRadius: 18, opacity: p, transform: `translateY(${(1 - p) * 14}px)`}}>{hien[i]}</span>
      </div>
    );
  }
  return null;
};

export const Quet: React.FC<{tai: number; mau: string; doc: boolean}> = ({tai, mau, doc}) => {
  const f = useCurrentFrame() - Math.round(tai * FPS);
  if (f < -9 || f > 10) return null;
  const p = interpolate(f, [-9, 0, 1, 10], [-115, 0, 0, 115], {...kep, easing: Easing.inOut(Easing.quad)});
  return <AbsoluteFill style={{background: mau, transform: doc ? `translateY(${-p}%)` : `translateX(${-p}%)`, boxShadow: '0 0 120px rgba(0,0,0,.5)'}} />;
};

/** Hinh da tach khoi trang. Dat trong MayQuay co vaNen. dau = giay bat dau canh, de dap dung nhip nhac */
export const HinhVat: React.FC<{v: Vat; anh: string; dau: number}> = ({v, anh, dau}) => {
  const f = useCurrentFrame(), t = f / FPS, h = VAT[anh]?.[v.ten];
  if (!h) return null;
  const nang = v.nang ? bat(f, 5, FPS) : 0, src = anhTrang(`${anh}_${v.ten}.png`), ox = (h.cx - h.x) * U, oy = (h.cy - h.y) * U;
  const b = v.bay ? interpolate(t, [v.bay[2], v.bay[3]], [0, 1], {...kep, easing: Easing.bezier(0.5, 0, 0.2, 1)}) : 0;
  const day: React.CSSProperties = {position: 'absolute', width: '100%', height: '100%'};
  return (
    <div style={{position: 'absolute', left: h.x * U, top: h.y * U, width: h.w * U, height: h.h * U, transformOrigin: `${ox}px ${oy}px`,
      transform: `translate(${(v.bay?.[0] ?? 0) * b * U}px, ${(v.bay?.[1] ?? 0) * b * U - nang * 14}px) scale(${1 + nang * 0.03 + nhipDap(t + dau) * (v.nhip ?? 0)})`, filter: `drop-shadow(0 ${8 + nang * 34}px ${10 + nang * 34}px rgba(20,25,40,.34))`}}>
      <Img src={src} style={{...day, transformOrigin: `${ox}px ${oy}px`, transform: `rotate(${(v.quay ?? 0) * t}deg)`}} />
      {v.quay && v.tinh ? <Img src={src} style={{...day, clipPath: `circle(${h.r * v.tinh * U}px at ${ox}px ${oy}px)`}} /> : null}
    </div>
  );
};
