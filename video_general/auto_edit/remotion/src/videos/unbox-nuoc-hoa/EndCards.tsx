import {AbsoluteFill, Img, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {FONT_FAMILY} from '../../fonts';
import {END_CARD_FROM} from './plan';

const CHOICES = [
  {image: 'media/unbox-nuoc-hoa/card_blue.jpg', name: 'John Varvatos\nArtisan Blu', rotate: 0},
  // Chu tren hop den bi nguoc trong canh quay nen xoay 180 do cho de doc
  {image: 'media/unbox-nuoc-hoa/card_black.jpg', name: 'Club de Nuit\nIntense Man', rotate: 180},
];

// Hai the anh cat tu chinh video goc de nguoi xem chon
export const EndCards: React.FC = () => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  if (frame < END_CARD_FROM) return null;
  const dim = Math.min(1, (frame - END_CARD_FROM) / 8);

  return (
    <AbsoluteFill>
      <AbsoluteFill style={{backgroundColor: '#05070a', opacity: 0.66 * dim}} />
      <div style={{position: 'absolute', top: 470, width: '100%', display: 'flex', justifyContent: 'center', gap: 40}}>
        {CHOICES.map((c, i) => {
          const enter = spring({frame: frame - END_CARD_FROM - i * 5, fps, config: {damping: 15}});
          return (
            <div key={c.image} style={{width: 440, opacity: enter, transform: `translateY(${(1 - enter) * 90}px)`}}>
              <div style={{position: 'relative', border: '6px solid #fff', borderRadius: 30, overflow: 'hidden'}}>
                <Img src={staticFile(c.image)} style={{display: 'block', width: '100%', transform: `rotate(${c.rotate}deg)`}} />
                <div
                  style={{
                    position: 'absolute',
                    left: 16,
                    top: 16,
                    width: 72,
                    height: 72,
                    borderRadius: 36,
                    backgroundColor: '#FFD60A',
                    display: 'flex',
                    justifyContent: 'center',
                    alignItems: 'center',
                    fontFamily: FONT_FAMILY,
                    fontWeight: 900,
                    fontSize: 44,
                    color: '#111',
                  }}
                >
                  {i + 1}
                </div>
              </div>
              <div
                style={{
                  marginTop: 22,
                  fontFamily: FONT_FAMILY,
                  fontWeight: 800,
                  fontSize: 42,
                  lineHeight: 1.3,
                  color: '#fff',
                  textAlign: 'center',
                  whiteSpace: 'pre-line',
                }}
              >
                {c.name}
              </div>
            </div>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};
