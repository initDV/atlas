#!/usr/bin/env node
"use strict";

const fs = require("node:fs/promises");
const path = require("node:path");
const { default: chromium, inflate } = require("@sparticuz/chromium");
const puppeteer = require("puppeteer-core");

const ROOT = path.resolve(__dirname, "..");
const DOMAIN_CATALOG_PATH = path.join(ROOT, "catalog", "domains.json");
const OUTPUT_ROOT = path.resolve(process.argv[2] || path.join(ROOT, "dist", "thumbnails"));

async function render() {
  const domainCatalog = JSON.parse(await fs.readFile(DOMAIN_CATALOG_PATH, "utf8"));
  const chromiumPackageDir = path.dirname(require.resolve("@sparticuz/chromium"));
  const linuxLibArchive = path.resolve(chromiumPackageDir, "../bin/al2023.tar.br");
  const linuxLibDir = await inflate(linuxLibArchive);
  process.env.LD_LIBRARY_PATH = [path.join(linuxLibDir, "lib"), process.env.LD_LIBRARY_PATH]
    .filter(Boolean)
    .join(path.delimiter);

  const [openSansRegular, openSansBold] = await Promise.all([
    fs.readFile(require.resolve("@fontsource/open-sans/files/open-sans-latin-400-normal.woff2")),
    fs.readFile(require.resolve("@fontsource/open-sans/files/open-sans-latin-700-normal.woff2")),
  ]);
  const fontCss = `
    @font-face{font-family:AtlasOpenSans;font-style:normal;font-weight:400;src:url(data:font/woff2;base64,${openSansRegular.toString("base64")}) format("woff2")}
    @font-face{font-family:AtlasOpenSans;font-style:normal;font-weight:700;src:url(data:font/woff2;base64,${openSansBold.toString("base64")}) format("woff2")}
  `;

  const browser = await puppeteer.launch({
    args: chromium.args,
    executablePath: await chromium.executablePath(),
    headless: true,
  });
  try {
    const page = await browser.newPage();
    await page.setViewport({ width: 240, height: 150, deviceScaleFactor: 1, isMobile: false });
    const allIds = new Set();
    for (const domain of domainCatalog.domains) {
      const slug = domain.slug;
      const domainDir = path.join(ROOT, "domains", slug);
      const manifest = JSON.parse(await fs.readFile(path.join(domainDir, "manifest.json"), "utf8"));
      const publicCatalog = JSON.parse(await fs.readFile(path.join(ROOT, "catalog", `${slug}-catalog.json`), "utf8"));
      const svgById = new Map();
      for (const entry of manifest.holograms) {
        const metadata = JSON.parse(await fs.readFile(path.join(domainDir, entry.metadata), "utf8"));
        svgById.set(metadata.id, path.join(domainDir, entry.svg));
      }
      if (publicCatalog.holograms.length !== svgById.size) {
        throw new Error(`${slug}: le catalogue et le manifeste n'ont pas le même nombre d'hologrammes`);
      }
      const outputDir = path.join(OUTPUT_ROOT, slug);
      await fs.mkdir(outputDir, { recursive: true });

      for (const item of publicCatalog.holograms) {
        if (allIds.has(`${slug}:${item.id}`)) throw new Error(`Identifiant dupliqué dans ${slug}: ${item.id}`);
        allIds.add(`${slug}:${item.id}`);
        const svgPath = svgById.get(item.id);
        if (!svgPath || item.thumb !== `${item.id}.png`) {
          throw new Error(`${slug}: miniature sans SVG correspondant: ${item.id}`);
        }
        const svg = await fs.readFile(svgPath, "utf8");
        const html = `<!doctype html><html><head><meta charset="utf-8"><style>
          ${fontCss}
          html,body{margin:0;padding:0;width:240px;height:150px;overflow:hidden;background:transparent}
          body>svg{display:block;width:240px!important;height:150px!important}
          svg text{font-family:AtlasOpenSans,Arial,Helvetica,sans-serif!important}
          svg,svg *{animation-play-state:paused!important;transition:none!important}
        </style></head><body>${svg}</body></html>`;
        await page.setContent(html, { waitUntil: "load" });
        const frozenAnimations = await page.evaluate(async () => {
          await Promise.all([
            document.fonts.load('400 16px "AtlasOpenSans"'),
            document.fonts.load('700 16px "AtlasOpenSans"'),
          ]);
          await document.fonts.ready;
          if (!document.fonts.check('400 16px "AtlasOpenSans"') || !document.fonts.check('700 16px "AtlasOpenSans"')) {
            throw new Error("Les polices Open Sans intégrées n’ont pas été chargées");
          }
          await new Promise((resolve) => requestAnimationFrame(() => requestAnimationFrame(resolve)));
          const animations = document.getAnimations();
          for (const animation of animations) {
            const timing = animation.effect?.getTiming() ?? {};
            const duration = Number.isFinite(timing.duration) ? timing.duration : 0;
            const delay = Number.isFinite(timing.delay) ? timing.delay : 0;
            animation.pause();
            animation.currentTime = Math.round(Math.max(0, delay + duration / 2));
          }
          await new Promise((resolve) => requestAnimationFrame(() => requestAnimationFrame(resolve)));
          await new Promise((resolve) => setTimeout(resolve, 80));
          if (animations.some((animation) => animation.playState === "running")) {
            throw new Error("Une animation n’est pas figée pour la miniature");
          }
          return animations.length;
        });
        const pngPath = path.join(outputDir, item.thumb);
        await page.screenshot({ path: pngPath, type: "png", omitBackground: true });
        console.log(`${slug}: ${item.id}.png (${frozenAnimations} CSS animation(s); still frame captured)`);
      }
    }
    console.log(`Chromium rendered ${allIds.size} transparent 240x150 thumbnails into ${OUTPUT_ROOT}`);
  } finally {
    await browser.close();
  }
}

render().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});
