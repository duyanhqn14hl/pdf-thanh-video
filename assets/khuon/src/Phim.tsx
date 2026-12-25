import React from 'react';
import {AbsoluteFill, Audio, Easing, Img, Sequence, interpolate, staticFile, useCurrentFrame} from 'remotion';
import {Canh, DAI, FPS, N, Vat, dauO, s} from './kieu';
import {MayQuay, PhuDe, Quet, SoLon, TRANG, U, VAT, anhTrang, bat, kep, nhipDap} from './dung';
import {CANH_RIENG} from './CanhRieng';
import {Ket} from './Ket';

const HinhVat: React.FC<{v: Vat; anh: string; dau: number}> = ({v, anh, dau}) => {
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

const CanhTrang: React.FC<{canh: Canh; doc: boolean}> = ({canh: c, doc}) => {
  const t = useCurrentFrame() / FPS, anh = c.anh ?? '', kho = TRANG[anh] ?? {w: 760, h: 900}, vat = c.vat ?? [];
  return (
    <AbsoluteFill>
      <MayQuay khoa={(doc ? c.doc : c.ngang) ?? []} anh={anh} nen={c.nen ?? N.mau.nen} vaNen={vat.length > 0}>
        {vat.map((v) => <HinhVat key={v.ten} v={v} anh={anh} dau={dauO(c.o)} />)}
        {(c.roi ?? []).map((r, i) => <div key={i} style={{position: 'absolute', width: kho.w * U, height: kho.h * U, opacity: interpolate(t, [r.tu, r.tu + 0.5, r.den, r.den + 0.5], [0, 0.6, 0.6, 0], kep), background: `radial-gradient(ellipse ${r.bk[0] * U}px ${r.bk[1] * U}px at ${r.tam[0] * U}px ${r.tam[1] * U}px, transparent 78%, #10161c 100%)`}} />)}
      </MayQuay>
      {c.so ? <SoLon {...c.so} doc={doc} /> : null}
    </AbsoluteFill>
  );
};

/** Nhac: theo bang amLuong [[giay, muc]...], tu ha xuong khi co loi doc */
const amNhac = (f: number) => {
  const t = f / FPS, A = N.nhac.amLuong;
  let nen = A[A.length - 1][1];
  for (let i = 0; i < A.length - 1; i++) if (t < A[i + 1][0]) { nen = interpolate(t, [A[i][0], A[i + 1][0]], [A[i][1], A[i + 1][1]], kep); break; }
  let noi = 0;
  N.loi.forEach((l, i) => { const d = DAI[i] ?? 0; if (d) noi = Math.max(noi, interpolate(t, [l.tai - 0.2, l.tai, l.tai + d, l.tai + d + 0.35], [0, 1, 1, 0], kep)); });
  return nen * (1 - noi * N.nhac.ha) * interpolate(t, [N.tong - 1, N.tong], [1, 0], kep);
};

export const Phim: React.FC<{doc: boolean}> = ({doc}) => (
  <AbsoluteFill style={{background: N.mau.nen}}>
    {N.canh.map((c, i) => {
      const a = s(dauO(c.o)), b = i < N.canh.length - 1 ? s(dauO(N.canh[i + 1].o)) : s(N.tong), Rieng = c.loai ? CANH_RIENG[c.loai] : undefined;
      if (c.loai && c.loai !== 'ket' && !Rieng) throw new Error(`Chua co canh rieng "${c.loai}" trong CanhRieng.tsx`);
      return <Sequence key={c.id} from={a} durationInFrames={b - a}>{c.loai === 'ket' ? <Ket doc={doc} /> : Rieng ? <Rieng canh={c} doc={doc} /> : <CanhTrang canh={c} doc={doc} />}</Sequence>;
    })}
    {N.canh.slice(1).map((c) => <Quet key={c.id} tai={dauO(c.o)} mau={c.mauQuet ?? c.nen ?? (c.loai === 'ket' ? N.ket.nen : N.mau.chinh)} doc={doc} />)}
    <PhuDe doc={doc} dai={DAI} />
    {DAI.map((_, i) => <Sequence key={i} from={Math.max(0, s(N.loi[i].tai - 0.03))}><Audio src={staticFile(`am/v${String(i + 1).padStart(2, '0')}.wav`)} /></Sequence>)}
    {N.tieng.map((x, i) => <Sequence key={i} from={Math.max(0, s(x.tai))} durationInFrames={x.dai ? s(x.dai) : undefined}><Audio src={staticFile('am/' + x.file)} volume={x.am} /></Sequence>)}
    {N.nhac.file ? <Audio src={staticFile('am/' + N.nhac.file)} volume={amNhac} loop /> : null}
  </AbsoluteFill>
);
