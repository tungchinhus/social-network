// Video "em Nhi": nen la clip goc, bong thoai co mui ten bam theo nguoi noi.
// Loi, moc thoi gian va vi tri dau tung nguoi: projects/2026-11-27_emnhi/data/ (tracks tao bang scripts/track_emnhi.py cua project)
import {AbsoluteFill, Freeze, OffthreadVideo, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import data from '../../../../../projects/2026-11-27_emnhi/data/emnhi.json';
import tracks from '../../../../../projects/2026-11-27_emnhi/data/emnhi_tracks.json';
import {FONT_FAMILY} from '../../fonts';
import {MeterBar, RingMark, StampMark, StickerMark} from './Effects';
import type {Meter, Ring, Stamp, Sticker, Zoom} from './Effects';

const YELLOW = '#FFD60A';
const PINK = '#FF4D8D';
const BLUE = '#1E88FF';
const RED = '#E5252A';
const INK = '#141414';
const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;

const SPEAKERS: Record<string, {name: string; color: string}> = {
  nhi: {name: 'Nhi', color: PINK},
  viet: {name: 'Việt', color: BLUE},
  do: {name: 'Áo đỏ hóng hớt', color: RED},
  mc: {name: 'MC hóng hớt', color: '#8E44EC'},
};

export const EMNHI_FPS = data.fps;
export const EMNHI_FRAMES = Math.round(data.totalSeconds * data.fps);

type Item = (typeof data.items)[number] & {track?: string; tip?: number[]; offscreen?: boolean; label?: string; slam?: boolean};

// Hieu ung tuy chon: du lieu cu khong co cac truong nay van dung duoc
const extra = data as unknown as {meter?: Meter; zooms?: Zoom[]; rings?: Ring[]; stickers?: Sticker[]; stamps?: Stamp[]};

// Vi tri dau nguoi tai mot khung hinh; ngoai doan thi giu diem dau/cuoi
const rawHeadAt = (name: string, frame: number) => {
  const {first, points} = tracks[name as keyof typeof tracks];
  const [x, y] = points[Math.max(0, Math.min(points.length - 1, frame - first))];
  return {x, y};
};

// Zoom giat vao mot nguoi: phong to quanh dau nguoi do, vao va ra trong 5 khung
const zoomAt = (frame: number) => {
  for (const z of extra.zooms ?? []) {
    const a = Math.round(z.from * data.fps);
    const b = Math.round(z.to * data.fps);
    if (frame >= a && frame < b) {
      const p = Math.min(1, (frame - a + 1) / 5, (b - frame) / 5);
      return {scale: 1 + (z.scale - 1) * p, origin: rawHeadAt(z.track, frame)};
    }
  }
  return null;
};

// Vi tri dau tren man hinh sau khi zoom
const headAt = (name: string, frame: number) => {
  const head = rawHeadAt(name, frame);
  const zoom = zoomAt(frame);
  if (!zoom) return head;
  const {scale, origin} = zoom;
  return {x: origin.x + (head.x - origin.x) * scale, y: origin.y + (head.y - origin.y) * scale};
};

const font = (size: number): React.CSSProperties => ({
  fontFamily: FONT_FAMILY,
  fontWeight: 900,
  fontSize: size,
  lineHeight: 1.3,
  textAlign: 'center',
  whiteSpace: 'pre',
});

const bubble = (background: string, color: string, shadow: string, size: number): React.CSSProperties => ({
  ...font(size),
  color,
  backgroundColor: background,
  border: `7px solid ${INK}`,
  borderRadius: 44,
  padding: '20px 40px 24px',
  boxShadow: `10px 12px 0 ${shadow}`,
  width: 'max-content',
});

const Body: React.FC<{item: Item; local: number}> = ({item, local}) => {
  const speaker = SPEAKERS[item.who ?? ''];

  if (item.kind === 'talk') {
    return (
      <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center'}}>
        <div
          style={{
            ...font(40),
            color: '#fff',
            backgroundColor: speaker.color,
            border: `6px solid ${INK}`,
            borderRadius: 30,
            padding: '0 30px 4px',
            marginBottom: -18,
            zIndex: 1,
          }}
        >
          {item.label ?? (item.offscreen ? `${speaker.name} (ngoài hình)` : speaker.name)}
        </div>
        <div style={bubble('#fff', INK, speaker.color, 56)}>{item.text}</div>
      </div>
    );
  }

  if (item.kind === 'tag') return <div style={bubble(speaker.color, '#fff', INK, 54)}>{item.text}</div>;

  if (item.kind === 'alarm') {
    const blink = Math.floor(local / 5) % 2 === 0;
    return <div style={bubble(blink ? RED : YELLOW, blink ? '#fff' : INK, INK, 78)}>{item.text}</div>;
  }

  if (item.kind === 'end') return <div style={bubble(YELLOW, INK, PINK, 66)}>{item.text}</div>;

  return <div style={bubble(YELLOW, INK, PINK, 70)}>{item.text}</div>;
};

// Mui ten tu giua bong thoai (bi bong che) toi nguoi noi
const Arrow: React.FC<{from: number[]; to: number[]; color: string; grow: number; local: number}> = ({
  from,
  to,
  color,
  grow,
  local,
}) => {
  const dx = to[0] - from[0];
  const dy = to[1] - from[1];
  const length = Math.hypot(dx, dy) || 1;
  const ux = dx / length;
  const uy = dy / length;
  const reach = length * Math.min(1, grow) - Math.abs(Math.sin(local / 4)) * 18; // nhun nhe de gay chu y
  const tip = [from[0] + ux * reach, from[1] + uy * reach];
  const base = [tip[0] - ux * 78, tip[1] - uy * 78];
  const wing = (s: number) => `${base[0] - uy * 46 * s},${base[1] + ux * 46 * s}`;
  const line = {x1: from[0], y1: from[1], x2: base[0], y2: base[1], strokeLinecap: 'round' as const};

  return (
    <svg width="1080" height="1920" style={{position: 'absolute', inset: 0}}>
      <line {...line} stroke={INK} strokeWidth={34} />
      <polygon points={`${tip.join(',')} ${wing(1)} ${wing(-1)}`} fill={color} stroke="#fff" strokeWidth={22} strokeLinejoin="round" />
      <polygon points={`${tip.join(',')} ${wing(1)} ${wing(-1)}`} fill={color} stroke={INK} strokeWidth={8} strokeLinejoin="round" />
      <line {...line} stroke={color} strokeWidth={18} />
    </svg>
  );
};

const Pop: React.FC<{item: Item}> = ({item}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const local = frame - Math.round(item.from * fps);
  const length = Math.round((item.to - item.from) * fps);
  if (local < 0 || local >= length) return null;
  // Tieu de hien ngay tu khung dau de lam anh dai dien
  const enter = item.from === 0 ? 1 : spring({frame: local, fps, config: {damping: 11, stiffness: 190}});
  const exit = item.kind === 'end' ? 1 : interpolate(local, [length - 3, length], [1, 0], clamp);
  const wiggle = Math.sin(local / 3.4) * 1.2;
  const slam = item.slam ? interpolate(local, [0, 6], [1.28, 1], clamp) : 1;

  let target: number[] | null = null;
  if (item.track) {
    const head = headAt(item.track, frame);
    target = [
      Math.max(30, Math.min(1050, head.x + item.tip![0])),
      Math.max(30, Math.min(1890, head.y + item.tip![1])),
    ];
  } else if (item.offscreen) {
    target = [1068, item.y]; // chi ra mep phai, khong chi vao ai trong hinh
  }

  return (
    <AbsoluteFill style={{opacity: exit}}>
      {target ? (
        <Arrow from={[item.x, item.y]} to={target} color={SPEAKERS[item.who!].color} grow={enter} local={local} />
      ) : null}
      <div
        style={{
          position: 'absolute',
          left: item.x,
          top: item.y,
          transform: `translate(-50%, -50%) scale(${enter * slam}) rotate(${wiggle}deg)`,
        }}
      >
        <Body item={item} local={local} />
      </div>
    </AbsoluteFill>
  );
};

const Hearts: React.FC = () => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const {from, to, track} = data.hearts;
  const local = frame - Math.round(from * fps);
  if (local < 0 || frame >= to * fps) return null;
  const head = headAt(track, frame);
  return (
    <AbsoluteFill>
      {Array.from({length: 7}, (_, i) => {
        const age = (local + i * 7) % 36;
        return (
          <div
            key={i}
            style={{
              ...font(44 + (i % 3) * 16),
              position: 'absolute',
              left: head.x + Math.sin(i * 2.4 + age / 7) * 130,
              top: head.y - 110 - age * 5,
              opacity: interpolate(age, [0, 5, 26, 36], [0, 1, 1, 0], clamp),
            }}
          >
            {i % 2 ? '💖' : '💕'}
          </div>
        );
      })}
    </AbsoluteFill>
  );
};

export const EmNhi: React.FC = () => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const clipFrames = Math.round(data.clipSeconds * fps);

  // Rung manh luc bao dong vua vang len
  const alarm = data.items.find((i) => i.kind === 'alarm')!;
  const since = frame - Math.round(alarm.from * fps);
  const amount = since >= 0 && since < 16 ? 18 * (1 - since / 16) : 0;
  const shake = amount
    ? `translate(${Math.sin(frame * 2.7) * amount}px, ${Math.cos(frame * 3.9) * amount}px) scale(1.05)`
    : undefined;

  const endAt = Math.round(data.items.find((i) => i.kind === 'end')!.from * fps);
  const ending = interpolate(frame, [endAt, endAt + 8], [0, 0.45], clamp);
  const video = <OffthreadVideo muted src={staticFile('media/emnhi/emnhi_base.mp4')} />;

  const zoom = zoomAt(frame);
  const zoomStyle = zoom
    ? {transform: `scale(${zoom.scale})`, transformOrigin: `${zoom.origin.x}px ${zoom.origin.y}px`}
    : undefined;

  return (
    <AbsoluteFill style={{backgroundColor: '#000'}}>
      <AbsoluteFill style={{transform: shake}}>
        <AbsoluteFill style={zoomStyle}>
          {frame < clipFrames - 2 ? video : <Freeze frame={clipFrames - 3}>{video}</Freeze>}
        </AbsoluteFill>
      </AbsoluteFill>
      <AbsoluteFill style={{backgroundColor: '#000', opacity: ending}} />
      <Hearts />
      {extra.rings?.map((ring) => <RingMark key={ring.from} ring={ring} headAt={headAt} />)}
      {data.items.map((item) => (
        <Pop key={item.from + item.kind} item={item as Item} />
      ))}
      {extra.stickers?.map((s) => <StickerMark key={s.from + s.emoji} sticker={s} headAt={headAt} />)}
      {extra.meter ? <MeterBar meter={extra.meter} /> : null}
      {extra.stamps?.map((stamp) => <StampMark key={stamp.from} stamp={stamp} />)}
    </AbsoluteFill>
  );
};
