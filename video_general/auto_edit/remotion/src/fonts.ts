import {continueRender, delayRender, staticFile, cancelRender} from 'remotion';

export const FONT_FAMILY = 'Be Vietnam Pro';

const handle = delayRender('Nap phong chu Be Vietnam Pro');

Promise.all(
  [
    ['BeVietnamPro-Bold.ttf', '700'],
    ['BeVietnamPro-ExtraBold.ttf', '800'],
    ['BeVietnamPro-Black.ttf', '900'],
  ].map(async ([file, weight]) => {
    const face = new FontFace(FONT_FAMILY, `url('${staticFile(`fonts/${file}`)}')`, {weight});
    await face.load();
    document.fonts.add(face);
  }),
)
  .then(() => continueRender(handle))
  .catch((err) => cancelRender(err));
