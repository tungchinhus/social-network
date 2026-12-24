import {AbsoluteFill, Composition, useCurrentFrame, useVideoConfig} from 'remotion';
import {Captions} from './videos/unbox-nuoc-hoa/Captions';
import {EmNhi, EMNHI_FPS, EMNHI_FRAMES} from './videos/emnhi/EmNhi';
import {EndCards} from './videos/unbox-nuoc-hoa/EndCards';
import {Footage} from './videos/unbox-nuoc-hoa/Footage';
import {Fun, shakeAt} from './videos/unbox-nuoc-hoa/Fun';
import {FPS, TOTAL_FRAMES} from './videos/unbox-nuoc-hoa/plan';

const Main: React.FC = () => (
  <AbsoluteFill>
    <Footage />
    <EndCards />
    <Captions />
  </AbsoluteFill>
);

// Ban vui nhon: them rung hinh, bong thoai va hieu ung; chu va the giu nguyen
const Vui: React.FC = () => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const shake = shakeAt(frame, fps);
  const moving = shake.x !== 0 || shake.y !== 0;

  return (
    <AbsoluteFill style={{backgroundColor: '#000'}}>
      <AbsoluteFill style={moving ? {transform: `translate(${shake.x}px, ${shake.y}px) scale(1.05)`} : undefined}>
        <Footage />
      </AbsoluteFill>
      <EndCards />
      <Captions />
      <Fun />
    </AbsoluteFill>
  );
};

export const Root: React.FC = () => (
  <>
    <Composition id="Main" component={Main} durationInFrames={TOTAL_FRAMES} fps={FPS} width={1080} height={1920} />
    <Composition id="Vui" component={Vui} durationInFrames={TOTAL_FRAMES} fps={FPS} width={1080} height={1920} />
    <Composition id="EmNhi" component={EmNhi} durationInFrames={EMNHI_FRAMES} fps={EMNHI_FPS} width={1080} height={1920} />
  </>
);
