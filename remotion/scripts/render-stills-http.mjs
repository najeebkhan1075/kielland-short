// Render stills against an already-bundled serveUrl served over HTTP on loopback.
// Usage: SERVE_URL=http://127.0.0.1:PORT node scripts/render-stills-http.mjs <outPrefix> <frames> [scale] [compId]
import { renderStill, selectComposition } from "@remotion/renderer";
const [prefix, frames, scale = "0.5", compId = "KiellandShort"] = process.argv.slice(2);
const serveUrl = process.env.SERVE_URL;
if (!serveUrl) throw new Error("SERVE_URL env required (http://127.0.0.1:PORT)");
import fs from "node:fs"; import os from "node:os"; import path from "node:path";
const findChrome=()=>{const base=path.join(os.homedir(),".cache","remotion");const walk=(d)=>{try{for(const e of fs.readdirSync(d,{withFileTypes:true})){const f=path.join(d,e.name);if(e.isDirectory()){const r=walk(f);if(r)return r;}else if(e.name==="chrome-headless-shell")return f;}}catch{}return undefined;};return walk(base);};
const browserExecutable = process.env.CHROME_BIN || findChrome() || path.resolve("node_modules/.remotion/chrome-headless-shell/linux64/chrome-headless-shell-linux64/chrome-headless-shell");
const chromiumOptions = { gl: "angle" };
const composition = await selectComposition({ serveUrl, id: compId, browserExecutable, chromiumOptions });
console.log("composition", composition.id, composition.durationInFrames, "frames");
const onBrowserLog = (l) => { if (l.type === "error" || l.type === "warning") console.log(`[${l.type}]`, l.text.slice(0, 300)); };
for (const f of frames.split(",").map(Number)) {
  const t0 = Date.now();
  await renderStill({ composition, serveUrl, frame: f, output: `${prefix}${f}.jpg`, imageFormat: "jpeg", jpegQuality: 88, scale: Number(scale),
    browserExecutable, chromiumOptions, timeoutInMilliseconds: 180000, onBrowserLog });
  console.log("still", f, ((Date.now() - t0) / 1000).toFixed(1) + "s");
}
