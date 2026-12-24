import {AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig} from 'remotion';
import captions from '../../../../../projects/2026-11-26_unbox-nuoc-hoa/data/captions.json';
import {FONT_FAMILY} from '../../fonts';
import {CLIP_FRAMES, PRODUCT_LABELS, TOTAL_FRAMES} from './plan';

const YELLOW = '#FFD60A';
const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;

type Caption = (typeof captions)[number];

const outlined = (size: number): React.CSSProperties => ({
  fontFamily: FONT_FAMILY,
  fontWeight: 900,
  fontSize: size,
  lineHeight: 1.28,
  color: '#fff',
  WebkitTextStroke: `${Math.round(size * 0.17)}px #000`,
  paintOrder: 'stroke fill',
  textShadow: '0 6px 18px rgba(0,0,0,0.55)',
  textAlign: 'center',
  whiteSpace: 'pre-line',
});

const Highlighted: React.FC<{text: string; keyword: string}> = ({text, keyword}) => {
  const [before, after] = text.split(keyword);
  return (
    <>
      {before}
      <span style={{color: YELLOW}}>{keyword}</span>
      {after}
    </>
  );
};

const Item: React.FC<{caption: Caption; from: number; to: number; isHook: boolean}> = ({caption, from, to, isHook}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  // Hook hien ngay tu khung dau de anh dai dien va giay dau tien da co chu
  const enter = isHook ? 1 : spring({frame: frame - from, fps, config: {damping: 15, stiffness: 190}});
  const pulse = isHook ? 1 + 0.08 * spring({frame: frame - 4, fps, config: {damping: 8}, durationInFrames: 24}) : 1;
  const exit = interpolate(frame, [to - 4, to], [1, 0], clamp);
  const label = PRODUCT_LABELS[String(caption.start)];

  return (
    <AbsoluteFill
      style={{
        justifyContent: caption.top ? 'flex-start' : 'flex-end',
        alignItems: 'center',
        paddingTop: caption.top ? (isHook ? 250 : 200) : 0,
        paddingBottom: caption.top ? 0 : 430,
        opacity: Math.min(1, enter * 1.4) * (to >= TOTAL_FRAMES ? 1 : exit),
      }}
    >
      <div
        style={{
          transform: `translateY(${(1 - enter) * 34}px) scale(${(0.86 + 0.14 * enter) * pulse})`,
          display: 'flex',
          flexDirection: 'column',
          alignItems: 'center',
          gap: 14,
        }}
      >
        {isHook || label ? (
          <div
            style={{
              fontFamily: FONT_FAMILY,
              fontWeight: 800,
              fontSize: 36,
              letterSpacing: 3,
              color: '#111',
              backgroundColor: YELLOW,
              borderRadius: 999,
              padding: '6px 30px',
            }}
          >
            {isHook ? 'KHUI HÀNG' : label}
          </div>
        ) : null}
        <div
          style={
            label
              ? {backgroundColor: 'rgba(8,10,14,0.68)', borderRadius: 34, padding: '14px 46px 22px'}
              : undefined
          }
        >
          <div style={outlined(isHook ? 98 : 76)}>
            <Highlighted text={caption.text} keyword={caption.key} />
          </div>
        </div>
      </div>
    </AbsoluteFill>
  );
};

export const Captions: React.FC = () => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();

  return (
    <>
      {captions.map((c, i) => {
        const from = Math.round(c.start * fps);
        // Cum cuoi giu nguyen trong luc dung khung ket
        const to = Math.round(c.end * fps) >= CLIP_FRAMES ? TOTAL_FRAMES : Math.round(c.end * fps);
        return frame >= from && frame < to ? <Item key={c.start} caption={c} from={from} to={to} isHook={i === 0} /> : null;
      })}
    </>
  );
};
