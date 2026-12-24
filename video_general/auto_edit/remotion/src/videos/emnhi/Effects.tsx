// Hieu ung hai: thanh do, vong khoanh, sticker bam dau, dau moc. Tat ca lay du lieu tu emnhi.json.
import {AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig} from 'remotion';
import {FONT_FAMILY} from '../../fonts';

const INK = '#141414';
const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;

export type Point = {x: number; y: number};
export type HeadAt = (name: string, frame: number) => Point;

export type Meter = {label: string; y: number; steps: {from: number; value: number}[]; burstAt: number; to: number};
export type Zoom = {from: number; to: number; track: string; scale: number};
export type Ring = {from: number; to: number; track: string; radius: number};
export type Sticker = {from: number; to: number; track: string; emoji: string; dx: number; dy: number};
export type Stamp = {from: number; to: number; text: string; x: number; y: number; rotate: number};

// Do dai (khung hinh) ke tu moc bat dau; null neu ngoai khoang
const useWindow = (from: number, to: number) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const local = frame - Math.round(from * fps);
  const length = Math.round((to - from) * fps);
  return local < 0 || local >= length ? null : {frame, fps, local, length};
};

// Thanh do tang dan theo tung nac, den burstAt thi "no"
export const MeterBar: React.FC<{meter: Meter}> = ({meter}) => {
  const start = meter.steps[0].from;
  const window = useWindow(start, meter.to);
  if (!window) return null;
  const {frame, fps, local, length} = window;

  const index = meter.steps.reduce((last, s, i) => (frame >= Math.round(s.from * fps) ? i : last), 0);
  const step = meter.steps[index];
  const since = frame - Math.round(step.from * fps);
  const previous = index === 0 ? 0 : meter.steps[index - 1].value;
  const value = Math.round(interpolate(since, [0, 14], [previous, step.value], clamp));
  const burst = frame - Math.round(meter.burstAt * fps);
  const blown = burst >= 0;

  const enter = spring({frame: local, fps, config: {damping: 12, stiffness: 180}});
  const bump = blown ? 1.15 : 1 + Math.max(0, 1 - since / 10) * 0.12;
  const shake = blown || step.value >= 90 ? Math.sin(frame * 2.9) * (blown ? 22 : 7) : 0;
  const color = blown || value >= 90 ? '#E5252A' : value >= 55 ? '#FF9F0A' : '#34C759';

  return (
    <div
      style={{
        position: 'absolute',
        left: 540,
        top: meter.y,
        width: 760,
        transform: `translate(calc(-50% + ${shake}px), 0) scale(${enter * bump})`,
        opacity: interpolate(local, [length - 4, length], [1, 0], clamp),
        backgroundColor: '#fff',
        border: `6px solid ${INK}`,
        borderRadius: 34,
        padding: '6px 28px 22px',
        boxShadow: `8px 10px 0 ${color}`,
        fontFamily: FONT_FAMILY,
        fontWeight: 900,
        fontSize: 46,
        color: INK,
        textAlign: 'center',
      }}
    >
      <div>{blown ? `${meter.label}: NỔ! 💥` : `${meter.label}: ${value}%`}</div>
      <div style={{height: 34, border: `5px solid ${INK}`, borderRadius: 20, overflow: 'hidden', marginTop: 4}}>
        <div style={{height: '100%', width: `${blown ? 100 : value}%`, backgroundColor: color}} />
      </div>
    </div>
  );
};

// Vong net dut xoay quanh dau
export const RingMark: React.FC<{ring: Ring; headAt: HeadAt}> = ({ring, headAt}) => {
  const window = useWindow(ring.from, ring.to);
  if (!window) return null;
  const {frame, fps, local, length} = window;
  const head = headAt(ring.track, frame);
  const enter = spring({frame: local, fps, config: {damping: 10, stiffness: 160}});
  const radius = ring.radius * interpolate(enter, [0, 1], [2.2, 1]);
  const circle = {cx: head.x, cy: head.y, r: radius, fill: 'none'};

  return (
    <svg width="1080" height="1920" style={{position: 'absolute', inset: 0, opacity: interpolate(local, [length - 4, length], [1, 0], clamp)}}>
      <circle {...circle} stroke={INK} strokeWidth={22} strokeDasharray="60 34" strokeDashoffset={-local * 5} strokeLinecap="round" />
      <circle {...circle} stroke="#FFD60A" strokeWidth={12} strokeDasharray="60 34" strokeDashoffset={-local * 5} strokeLinecap="round" />
    </svg>
  );
};

export const StickerMark: React.FC<{sticker: Sticker; headAt: HeadAt}> = ({sticker, headAt}) => {
  const window = useWindow(sticker.from, sticker.to);
  if (!window) return null;
  const {frame, fps, local} = window;
  const head = headAt(sticker.track, frame);
  const enter = spring({frame: local, fps, config: {damping: 9, stiffness: 200}});

  return (
    <div
      style={{
        position: 'absolute',
        left: Math.max(90, Math.min(990, head.x + sticker.dx)),
        top: Math.max(90, Math.min(1830, head.y + sticker.dy + Math.sin(local / 4) * 14)),
        transform: `translate(-50%, -50%) scale(${enter}) rotate(${Math.sin(local / 5) * 12}deg)`,
        fontSize: 130,
        filter: 'drop-shadow(0 6px 6px rgba(0,0,0,0.45))',
      }}
    >
      {sticker.emoji}
    </div>
  );
};

// Dau moc dap xuong
export const StampMark: React.FC<{stamp: Stamp}> = ({stamp}) => {
  const window = useWindow(stamp.from, stamp.to);
  if (!window) return null;
  const {local} = window;
  const scale = interpolate(local, [0, 5, 7, 9], [2.8, 0.9, 1.06, 1], clamp);

  return (
    <AbsoluteFill>
      <div
        style={{
          position: 'absolute',
          left: stamp.x,
          top: stamp.y,
          transform: `translate(-50%, -50%) scale(${scale}) rotate(${stamp.rotate}deg)`,
          opacity: interpolate(local, [0, 3], [0, 1], clamp),
          fontFamily: FONT_FAMILY,
          fontWeight: 900,
          fontSize: 92,
          color: '#D70015',
          backgroundColor: 'rgba(255,255,255,0.9)',
          border: '14px double #D70015',
          borderRadius: 24,
          padding: '4px 40px 12px',
          whiteSpace: 'pre',
        }}
      >
        {stamp.text}
      </div>
    </AbsoluteFill>
  );
};
