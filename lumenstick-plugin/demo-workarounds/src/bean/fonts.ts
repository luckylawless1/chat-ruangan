// Local font loader (VM workaround): the sandbox headless Chrome cannot reach
// fonts.gstatic.com (SSL through the egress proxy), so Fredoka + Lilita One are
// served from public/fonts/ instead of @remotion/google-fonts.
import { continueRender, delayRender, staticFile } from "remotion";

const FONTS: Array<{ family: string; weight: string; file: string }> = [
  { family: "Fredoka", weight: "500", file: "fonts/Fredoka-500.woff2" },
  { family: "Fredoka", weight: "600", file: "fonts/Fredoka-600.woff2" },
  { family: "Fredoka", weight: "700", file: "fonts/Fredoka-700.woff2" },
  { family: "Lilita One", weight: "400", file: "fonts/LilitaOne-400.woff2" },
];

const handle = delayRender("Loading local fonts (Fredoka, Lilita One)");
Promise.all(
  FONTS.map(async (f) => {
    const face = new FontFace(f.family, `url(${staticFile(f.file)})`, {
      weight: f.weight,
      style: "normal",
    });
    await face.load();
    document.fonts.add(face);
  })
)
  .then(() => continueRender(handle))
  .catch((err) => {
    // eslint-disable-next-line no-console
    console.error("Local font load failed", err);
    continueRender(handle);
  });

export const HAND = "Fredoka";
export const TITLE = "Lilita One";
