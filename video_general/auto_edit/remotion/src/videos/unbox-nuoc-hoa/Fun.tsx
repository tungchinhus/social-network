import {AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig} from 'remotion';
import {FONT_FAMILY} from '../../fonts';
import fun from '../../../../../projects/2026-11-26_unbox-nuoc-hoa/data/fun.json';

const YELLOW = '#FFD60A';
const PINK = '#FF4D8D';
const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;

const font = (size: number): React.CSSProperties => ({
  fontFamily: FONT_FAMILY,
  fontWeight: 900,
  fontSize: size,
  lineHeight: 1.25,
  textAlign: 'center',
  whiteSpace: 'pre-line',
});

// Bong thoai nay ra roi lac nhe
const Sticker: React.FC<{item: (typeof fun.stickers)[number]}> = ({item}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const local = frame - Math.round(item.t * fps);
  const length = Math.round(item.dur * fps);
  if (local < 0 || local >= length) return null;
  const enter = spring({frame: local, fps, config: {damping: 9, stiffness: 180}});
  const exit = interpolate(local, [length - 5, length], [1, 0], clamp);
  const wiggle = Math.sin(local / 3.2) * 2.2;

  return (
    <div
      style={{
        position: 'absolute',
        left: item.x,
        top: item.y,
        transform: `translate(-50%, -50%) scale(${enter * exit}) rotate(${item.rot + wiggle}deg)`,
      }}
    >
      <div
        style={{
          ...font(52),
          color: '#141414',
          backgroundColor: '#fff',
          border: '7px solid #141414',
          borderRadius: 40,
          padding: '14px 38px 18px',
          boxShadow: `10px 12px 0 ${YELLOW}`,
          width: 'max-content',
        }}
      >
        {item.text}
      </div>
    </div>
  );
};

// Tia no + chu "TEN TEN" / "BUM" va phao giay khi lo san pham
const Burst: React.FC<{item: (typeof fun.reveals)[number]}> = ({item}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const local = frame - Math.round(item.t * fps);
  if (local < 0 || local >= 40) return null;
  const enter = spring({frame: local, fps, config: {damping: 8, stiffness: 220}});
  const exit = interpolate(local, [32, 40], [1, 0], clamp);
  const star = Array.from({length: 24}, (_, i) => {
    const r = i % 2 ? 125 : 190;
    const a = (i / 24) * Math.PI * 2;
    return `${200 + r * Math.cos(a)},${200 + r * Math.sin(a)}`;
  }).join(' ');

  return (
    <AbsoluteFill style={{opacity: exit}}>
      {Array.from({length: 26}, (_, i) => {
        const angle = (i / 26) * Math.PI * 2 + (i % 3) * 0.2;
        const dist = (240 + (i % 5) * 70) * interpolate(local, [0, 18], [0, 1], clamp);
        return (
          <div
            key={i}
            style={{
              position: 'absolute',
              left: item.x + Math.cos(angle) * dist,
              top: item.y + Math.sin(angle) * dist + local * local * 0.18,
              width: 18,
              height: 30,
              borderRadius: 5,
              backgroundColor: [YELLOW, PINK, '#35D0FF', '#7CF27C'][i % 4],
              transform: `rotate(${local * 14 + i * 40}deg)`,
            }}
          />
        );
      })}
      <div
        style={{
          position: 'absolute',
          left: item.x - 200,
          top: item.y - 200,
          width: 400,
          height: 400,
          transform: `scale(${enter * 0.82}) rotate(${local * 0.7 - 12}deg)`,
        }}
      >
        <svg width="400" height="400" viewBox="0 0 400 400">
          <polygon points={star} fill={YELLOW} stroke="#141414" strokeWidth="9" strokeLinejoin="round" />
        </svg>
        <div style={{position: 'absolute', inset: 0, display: 'flex', alignItems: 'center', justifyContent: 'center'}}>
          <div style={{...font(item.text.length > 5 ? 54 : 76), color: '#141414'}}>{item.text}</div>
        </div>
      </div>
    </AbsoluteFill>
  );
};

// Dau hoi nhap nhay quanh cau hoi mo dau
const QuestionMarks: React.FC = () => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  if (frame >= fun.questionMarks.to * fps) return null;
  const marks = [
    [130, 560, -22, 130],
    [940, 600, 18, 160],
    [190, 130, 14, 100],
    [900, 150, -16, 115],
  ];
  return (
    <AbsoluteFill>
      {marks.map(([x, y, rot, size], i) => {
        const enter = spring({frame: frame - 4 - i * 10, fps, config: {damping: 7}});
        return (
          <div
            key={i}
            style={{
              ...font(size),
              position: 'absolute',
              left: x,
              top: y,
              color: i % 2 ? PINK : YELLOW,
              WebkitTextStroke: '14px #141414',
              paintOrder: 'stroke fill',
              transform: `translate(-50%, -50%) scale(${enter}) rotate(${rot + Math.sin(frame / 4 + i) * 9}deg)`,
            }}
          >
            ?
          </div>
        );
      })}
    </AbsoluteFill>
  );
};

// Kinh lup ve bang SVG luot vao soi logo
const Magnifier: React.FC = () => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const {from, to, x, y} = fun.magnifier;
  const local = frame - Math.round(from * fps);
  if (local < 0 || frame >= Math.round(to * fps)) return null;
  const enter = spring({frame: local, fps, config: {damping: 13}});
  return (
    <svg
      width="380"
      height="380"
      viewBox="0 0 380 380"
      style={{
        position: 'absolute',
        left: x - 150 + (1 - enter) * 600 + Math.sin(local / 5) * 14,
        top: y - 150 + (1 - enter) * 300,
      }}
    >
      <line x1="238" y1="238" x2="345" y2="345" stroke="#141414" strokeWidth="46" strokeLinecap="round" />
      <line x1="240" y1="240" x2="343" y2="343" stroke={PINK} strokeWidth="26" strokeLinecap="round" />
      <circle cx="150" cy="150" r="125" fill="rgba(160,220,255,0.14)" stroke="#141414" strokeWidth="30" />
      <circle cx="150" cy="150" r="125" fill="none" stroke={YELLOW} strokeWidth="14" />
      <path d="M 80 110 Q 105 65 150 60" fill="none" stroke="#fff" strokeWidth="13" strokeLinecap="round" opacity="0.8" />
    </svg>
  );
};

export const Fun: React.FC = () => (
  <>
    <QuestionMarks />
    <Magnifier />
    {fun.reveals.map((r) => (
      <Burst key={r.t} item={r} />
    ))}
    {fun.stickers.map((s) => (
      <Sticker key={s.t} item={s} />
    ))}
  </>
);

// Do rung (px) cua khung hinh: manh luc lo hang, tang dan luc trong don
export const shakeAt = (frame: number, fps: number) => {
  let amount = 0;
  for (const r of fun.reveals) {
    const local = frame - Math.round(r.t * fps);
    if (local >= 0 && local < 10) amount = 20 * (1 - local / 10);
  }
  for (const d of fun.drumrolls) {
    const progress = (frame / fps - d.from) / (d.to - d.from);
    if (progress >= 0 && progress < 1) amount = 7 * progress;
  }
  return {x: Math.sin(frame * 2.7) * amount, y: Math.cos(frame * 3.9) * amount};
};
