import React from 'react';
import {Canh} from './kieu';
/** Canh co chuyen dong rieng (tim vo, xe chay, thap sang dan...). Khoa = "loai" trong noi-dung.json. Mau: references/chuyen-dong.md */
export const CANH_RIENG: Record<string, React.FC<{canh: Canh; doc: boolean}>> = {};
