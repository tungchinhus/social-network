import {AbsoluteFill, Freeze, OffthreadVideo, Easing, interpolate, staticFile, useCurrentFrame} from 'remotion';
import {CLIP_FRAMES, CUTS, FLASH_CUTS, ZOOMS} from './plan';

const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const SETTLE = 8; // so khung cho hieu ung chuyen canh

// Nen video: zoom nhe + chuyen canh "lang xuong" tai diem noi, khong lam doi thoi luong
export const Footage: React.FC = () => {
  const frame = useCurrentFrame();

  const zoom = ZOOMS.find((z) => frame >= z.start && frame < z.end);
  const zoomScale = zoom
    ? interpolate(frame, [zoom.start, zoom.end - 1], [zoom.from, zoom.to], {
        ...clamp,
        easing: Easing.inOut(Easing.ease),
      })
    : 1;

  const cut = CUTS.find((c) => frame >= c && frame < c + SETTLE);
  const settle =
    cut === undefined ? 0 : interpolate(frame, [cut, cut + SETTLE], [1, 0], {...clamp, easing: Easing.out(Easing.cubic)});

  const flashCut = FLASH_CUTS.find((c) => frame >= c && frame < c + 6);
  const flash = flashCut === undefined ? 0 : interpolate(frame, [flashCut, flashCut + 6], [0.32, 0], clamp);

  const video = <OffthreadVideo muted src={staticFile('media/unbox-nuoc-hoa/cut_base.mp4')} />;

  return (
    <AbsoluteFill style={{backgroundColor: '#000'}}>
      <AbsoluteFill
        style={{
          transform: `scale(${zoomScale * (1 + 0.05 * settle)})`,
          transformOrigin: zoom ? zoom.origin : '50% 50%',
          filter: settle > 0.01 ? `blur(${7 * settle}px)` : undefined,
        }}
      >
        {frame < CLIP_FRAMES ? video : <Freeze frame={CLIP_FRAMES - 1}>{video}</Freeze>}
      </AbsoluteFill>
      {flash > 0 ? <AbsoluteFill style={{backgroundColor: '#fff', opacity: flash}} /> : null}
    </AbsoluteFill>
  );
};
