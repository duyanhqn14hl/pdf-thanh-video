import React from 'react';
import {AbsoluteFill, Easing, Img, interpolate, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {FPS, N, dauO, s} from './kieu';
import {DAU, THAN, TRANG, anhTrang, bat, kep} from './dung';
const HUONG = [[-1500, -700, -40], [1500, -600, 35], [-1400, 800, 30], [1500, 800, -38], [0, -1500, 25], [0, 1500, -22]];
/** Cac trang bay ve thanh chong, bia dap xuong, hien ten + ma QR + ghi cong */
export const Ket: React.FC<{doc: boolean}> = ({doc}) => {
  const f = useCurrentFrame(), {width, height} = useVideoConfig(), K = N.ket;
  const het = s(N.tong) - s(dauO(N.canh[N.canh.length - 1].o));
  const hien = (tu: number) => { const p = bat(f, s(tu), FPS); return {opacity: Math.min(1, p * 1.3), transform: `translateY(${(1 - p) * 40}px)`}; };
  const dap = s(1.38), bp = interpolate(f, [dap - 11, dap], [0, 1], {...kep, easing: Easing.in(Easing.cubic)});
  const day = interpolate(f, [s(1.55), s(2.2)], [0, 1], {...kep, easing: Easing.bezier(0.4, 0, 0.15, 1)});
  const tl = (TRANG[K.bia]?.w ?? 760) / 900, H = Math.min(doc ? 660 : 760, (doc ? 860 : 760) / tl), W = H * tl; // bia dung hay ngang deu vua
  const cx = width / 2 + (doc ? 0 : -470 * day), cy = doc ? height / 2 - 390 * day : height / 2;
  const nay = f >= dap ? Math.exp(-(f - dap) / 4) * 0.05 : 0, xoay = -14 * day + interpolate(f, [s(2.2), Math.max(het, s(2.3))], [0, 8], kep);
  return (
    <AbsoluteFill style={{background: K.nen, overflow: 'hidden', perspective: 2400, color: 'white'}}>
      <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 42%, rgba(255,255,255,.24), rgba(0,0,0,.36) 100%)'}} />
      <div style={{position: 'absolute', left: cx - W / 2, top: cy - H / 2, width: W, height: H, transformStyle: 'preserve-3d', transform: `rotateY(${-xoay}deg) scale(${1 - nay})`}}>
        {f < dap ? K.to.slice(0, 6).map((a, i) => {
          const p = interpolate(f, [s(0.02 + i * 0.14), s(0.55 + i * 0.13)], [0, 1], {...kep, easing: Easing.out(Easing.cubic)}), r = (TRANG[a]?.w ?? 760) / 900;
          const h = Math.min(H * 0.86, (doc ? 940 : 1100) / r), w = h * r, g = HUONG[i];
          return <Img key={i} src={anhTrang(a + '.jpg')} style={{position: 'absolute', left: (W - w) / 2, top: (H - h) / 2, width: w, height: h, boxShadow: '0 20px 50px rgba(0,0,0,.4)', transform: `translate(${g[0] * (1 - p)}px, ${g[1] * (1 - p)}px) rotate(${g[2] * (1 - p) + (i - 2.5) * 5}deg)`}} />;
        }) : [...Array(10)].map((_, i) => <div key={i} style={{position: 'absolute', inset: 4, background: i === 0 ? N.mau.nen : i % 2 ? '#efece4' : '#d8d4ca', transform: `translateZ(${-46 + i * 4.4}px)`, boxShadow: i === 0 ? '0 50px 110px rgba(0,0,0,.55)' : undefined}} />)}
        <div style={{position: 'absolute', inset: 0, opacity: bp > 0 ? 1 : 0, transform: `translateY(${(1 - bp) * -height}px) scale(${1.5 - bp * 0.5})`}}>
          <Img src={anhTrang(K.bia + '.jpg')} style={{width: '100%', height: '100%'}} />
          <div style={{position: 'absolute', inset: 0, background: 'linear-gradient(90deg, rgba(0,0,0,.28), rgba(255,255,255,.2) 2.5%, rgba(0,0,0,.1) 4%, transparent 7%)'}} />
        </div>
      </div>
      <div style={{position: 'absolute', display: 'flex', flexDirection: 'column', gap: doc ? 22 : 26, ...(doc ? {left: 70, right: 70, top: 960, alignItems: 'center', textAlign: 'center'} : {left: 920, width: 920, top: 0, bottom: 0, justifyContent: 'center', alignItems: 'flex-start'})}}>
        <div style={{...hien(1.75), fontFamily: DAU, fontWeight: 800, fontSize: Math.min(doc ? 100 : 118, 1650 / Math.max(...K.tieuDe.map((x) => x.length))), lineHeight: 1.16, letterSpacing: -2}}>{K.tieuDe.map((x, i) => <div key={i}>{x}</div>)}</div>
        {K.dong.map((d, i) => <div key={i} style={{...hien(d.tai), fontFamily: THAN, fontWeight: 700, fontSize: doc ? 38 : 42, lineHeight: 1.35, ...(d.kieu === 'the' ? {background: N.mau.nen, padding: '16px 32px', borderRadius: 14} : {})}}>{d.chu}</div>)}
        {K.qr ? <div style={{...hien(K.nhoTai - 0.4), display: 'flex', alignItems: 'center', gap: 26, textAlign: 'left', fontFamily: THAN, fontWeight: 700, fontSize: 34}}><Img src={staticFile(K.qr)} style={{width: doc ? 190 : 200, height: doc ? 190 : 200, objectFit: 'contain', background: 'white', padding: 10, borderRadius: 12}} /><span style={{maxWidth: 420}}>{K.qrChu}</span></div> : null}
        <div style={{...hien(K.nhoTai), fontFamily: THAN, fontWeight: 700, fontSize: doc ? 24 : 25, lineHeight: 1.5}}>{K.nho.map((x, i) => <div key={i}>{x}</div>)}</div>
      </div>
      <AbsoluteFill style={{background: 'black', opacity: interpolate(f, [het - 14, het - 1], [0, 1], kep)}} />
    </AbsoluteFill>
  );
};
