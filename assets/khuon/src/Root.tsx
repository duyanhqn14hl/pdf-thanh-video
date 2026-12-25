import React from 'react';
import {Composition} from 'remotion';
import {Phim} from './Phim';
import {FPS, N, s} from './kieu';
export const Root: React.FC = () => (
  <>
    <Composition id="Ngang" component={Phim} width={1920} height={1080} fps={FPS} durationInFrames={s(N.tong)} defaultProps={{doc: false}} />
    <Composition id="Doc" component={Phim} width={1080} height={1920} fps={FPS} durationInFrames={s(N.tong)} defaultProps={{doc: true}} />
  </>
);
