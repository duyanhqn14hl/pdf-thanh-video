import tho from './noi-dung.json';
import giong from './giong.json';
export type Khoa = {t: number; x: number; y: number; z: number; rx?: number; ry?: number; rz?: number};
/** roi = lam toi ca trang, chua lai vung hinh bau duc (tam, ban kinh) trong khoang tu-den */
export type Roi = {tam: [number, number]; bk: [number, number]; tu: number; den: number};
/** quay: do/giay; tinh: ban kinh phan giua dung yen (0-1); nhip: phong theo nhip; bay: [dx, dy, tu, den] */
export type Vat = {ten: string; quay?: number; tinh?: number; nhip?: number; nang?: boolean; bay?: [number, number, number, number]};
export type So = {so: string; duoi: string; tu: number; den: number; mau: string; ben: string};
export type Canh = {id: string; o: number; loai?: string; anh?: string; nen?: string; mauQuet?: string; ngang?: Khoa[]; doc?: Khoa[]; so?: So; roi?: Roi[]; vat?: Vat[]};
export type Loi = {hien: string[]; doc?: string; tai: number; nghi?: number; toc?: number};
export type NoiDung = {
  tong: number; mau: {nen: string; chinh: string; phu: string}; chu: {tieuDe: string; than: string};
  nhac: {file: string; bpm: number; lech: number; amLuong: number[][]; ha: number};
  canh: Canh[]; loi: Loi[]; tieng: {file: string; tai: number; am: number; dai?: number}[];
  ket: {bia: string; to: string[]; nen: string; tieuDe: string[]; dong: {chu: string; tai: number; kieu: string}[]; nho: string[]; nhoTai: number; qr: string; qrChu: string};
};
export const N = tho as unknown as NoiDung;
export const DAI = giong as number[];
export const FPS = 30;
export const s = (t: number) => Math.round(t * FPS);
export const dauO = (k: number) => (k === 0 ? 0 : N.nhac.lech + (k * 240) / N.nhac.bpm);
