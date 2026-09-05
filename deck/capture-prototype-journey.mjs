import { spawn } from "node:child_process";
import fs from "node:fs/promises";
import os from "node:os";
import path from "node:path";
import { pathToFileURL } from "node:url";

const ROOT = path.resolve(import.meta.dirname, "..");
const APP = path.join(ROOT, "prototype", "fit-watch", "app", "index.html");
const OUT = path.join(ROOT, "deck", "assets", "prototype-journey");
const CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome";
const PORT = 9333;

await fs.mkdir(OUT, { recursive: true });
const profile = await fs.mkdtemp(path.join(os.tmpdir(), "fit-watch-capture-"));
const chrome = spawn(CHROME, [
  "--headless=new",
  "--disable-gpu",
  "--hide-scrollbars",
  "--allow-file-access-from-files",
  `--remote-debugging-port=${PORT}`,
  `--user-data-dir=${profile}`,
  "--window-size=1280,980",
  pathToFileURL(APP).href,
], { stdio: "ignore" });

const sleep = ms => new Promise(resolve => setTimeout(resolve, ms));

async function endpoint() {
  for (let i = 0; i < 50; i++) {
    try {
      const pages = await (await fetch(`http://127.0.0.1:${PORT}/json`)).json();
      const page = pages.find(item => item.type === "page" && item.url.includes("index.html"));
      if (page) return page.webSocketDebuggerUrl;
    } catch {}
    await sleep(100);
  }
  throw new Error("Chrome did not expose the prototype page");
}

const ws = new WebSocket(await endpoint());
await new Promise((resolve, reject) => {
  ws.addEventListener("open", resolve, { once: true });
  ws.addEventListener("error", reject, { once: true });
});

let nextId = 0;
const pending = new Map();
ws.addEventListener("message", event => {
  const message = JSON.parse(event.data);
  if (!message.id || !pending.has(message.id)) return;
  const { resolve, reject } = pending.get(message.id);
  pending.delete(message.id);
  if (message.error) reject(new Error(message.error.message));
  else resolve(message.result);
});

function cdp(method, params = {}) {
  const id = ++nextId;
  return new Promise((resolve, reject) => {
    pending.set(id, { resolve, reject });
    ws.send(JSON.stringify({ id, method, params }));
  });
}

async function evaluate(expression) {
  const result = await cdp("Runtime.evaluate", { expression, awaitPromise: true, returnByValue: true });
  if (result.exceptionDetails) throw new Error(result.exceptionDetails.text);
  return result.result.value;
}

async function capture(name) {
  await sleep(180);
  const rect = await evaluate(`(() => {
    const r = document.querySelector('.phone').getBoundingClientRect();
    return {x:r.x, y:r.y, width:r.width, height:r.height};
  })()`);
  const result = await cdp("Page.captureScreenshot", {
    format: "png",
    fromSurface: true,
    captureBeyondViewport: true,
    clip: { ...rect, scale: 1.5 },
  });
  await fs.writeFile(path.join(OUT, name), Buffer.from(result.data, "base64"));
}

try {
  await cdp("Page.enable");
  await cdp("Runtime.enable");
  await cdp("Emulation.setDeviceMetricsOverride", {
    width: 1280,
    height: 980,
    deviceScaleFactor: 1,
    mobile: false,
  });
  await sleep(500);

  await evaluate(`document.querySelector('[data-size="M"]').click()`);
  await evaluate(`document.querySelector('#viewport').scrollTop = document.querySelector('#viewport').scrollHeight`);
  await capture("01-choose-size.png");

  await evaluate(`document.querySelector('[data-pdpheart]').click()`);
  await evaluate(`document.querySelector('#viewport').scrollTop = document.querySelector('#viewport').scrollHeight`);
  await capture("02-see-evidence.png");

  await evaluate(`document.querySelector('[data-follow]').click()`);
  await evaluate(`document.querySelector('[data-jump]').click()`);
  await capture("03-whatsapp-alert.png");

  await evaluate(`document.querySelector('[data-open]').click()`);
  await capture("04-exact-review.png");
} finally {
  ws.close();
  chrome.kill("SIGTERM");
  await fs.rm(profile, { recursive: true, force: true });
}

console.log(`Wrote prototype journey screenshots to ${OUT}`);
