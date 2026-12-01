// Take screenshots of every interface with headless Microsoft Edge (or Chrome).
// Usage: node tools/screens/shoot.mjs   (start the apps first, see tools/screens/README.md)
// Uses only Node's built-in fetch and WebSocket (Node 22+), so nothing has to be installed.
import { spawn } from "node:child_process";
import { mkdtempSync, writeFileSync, existsSync, mkdirSync } from "node:fs";
import { tmpdir } from "node:os";
import { join, dirname, resolve } from "node:path";
import { fileURLToPath } from "node:url";
import shots from "./shots.mjs";

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), "../..");
const BROWSERS = [
  process.env.BROWSER,
  "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe",
  "C:/Program Files/Microsoft/Edge/Application/msedge.exe",
  "C:/Program Files/Google/Chrome/Application/chrome.exe",
  "/usr/bin/google-chrome", "/usr/bin/chromium",
].filter(Boolean);
const exe = BROWSERS.find((b) => existsSync(b));
if (!exe) throw new Error("No Edge or Chrome found. Set BROWSER to its path.");

const PORT = 9333;
const proc = spawn(exe, ["--headless=new", `--remote-debugging-port=${PORT}`, `--user-data-dir=${mkdtempSync(join(tmpdir(), "shots-"))}`, "--no-first-run", "--hide-scrollbars", "about:blank"], { stdio: "ignore" });
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

let version;
for (let i = 0; i < 40 && !version; i++) {
  try { version = await (await fetch(`http://127.0.0.1:${PORT}/json/version`)).json(); } catch { await sleep(250); }
}
const ws = new WebSocket(version.webSocketDebuggerUrl);
await new Promise((r) => ws.addEventListener("open", r, { once: true }));
let seq = 0;
const pending = new Map();
ws.addEventListener("message", (e) => {
  const m = JSON.parse(e.data);
  if (m.id && pending.has(m.id)) { pending.get(m.id)(m); pending.delete(m.id); }
});
const send = (method, params = {}, sessionId) => new Promise((res, rej) => {
  const id = ++seq;
  pending.set(id, (m) => (m.error ? rej(new Error(method + ": " + m.error.message)) : res(m.result)));
  ws.send(JSON.stringify({ id, method, params, sessionId }));
});

async function shoot(s) {
  const { targetId } = await send("Target.createTarget", { url: "about:blank" });
  const { sessionId } = await send("Target.attachToTarget", { targetId, flatten: true });
  const call = (m, p) => send(m, p, sessionId);
  const [w, h] = s.size || [1280, 800];
  await call("Emulation.setDeviceMetricsOverride", { width: w, height: h, deviceScaleFactor: 1, mobile: w < 600 });
  await call("Emulation.setEmulatedMedia", { features: [{ name: "prefers-color-scheme", value: s.theme || "dark" }] });
  const ready = async () => {
    for (let i = 0; i < 60; i++) {
      await sleep(150);
      try {
        const r = await call("Runtime.evaluate", { expression: "document.readyState", returnByValue: true });
        if (r.result.value === "complete") return;
      } catch { /* page is changing */ }
    }
  };
  await call("Page.navigate", { url: s.url });
  await ready();
  for (const step of s.steps || []) {
    const r = await call("Runtime.evaluate", { expression: `(async () => { ${step} })()`, awaitPromise: true, returnByValue: true });
    if (r.exceptionDetails) throw new Error(`${s.file}: ${r.exceptionDetails.exception?.description || r.exceptionDetails.text}`);
    await ready();
  }
  await sleep(s.wait ?? 600); // let the entrance animations finish
  const { data } = await call("Page.captureScreenshot", { format: "png" });
  const out = join(ROOT, s.file);
  mkdirSync(dirname(out), { recursive: true });
  writeFileSync(out, Buffer.from(data, "base64"));
  await send("Target.closeTarget", { targetId });
  console.log("saved", s.file);
}

const only = process.argv[2];
let failed = 0;
for (const s of shots) {
  if (only && !s.file.includes(only)) continue;
  try { await shoot(s); } catch (e) { failed++; console.error("FAILED", s.file, e.message); }
}
ws.close();
proc.kill();
process.exit(failed ? 1 : 0);
