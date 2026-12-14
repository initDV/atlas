#!/usr/bin/env node
"use strict";

const fs = require("node:fs/promises");
const path = require("node:path");
const { performance } = require("node:perf_hooks");
const { default: chromium, inflate } = require("@sparticuz/chromium");
const puppeteer = require("puppeteer-core");

const ROOT = path.resolve(__dirname, "..");
const OUTPUT_DIR = path.resolve(process.argv[2] || path.join(ROOT, "dist", "render-cost"));
const SAMPLE_COUNT = Number(process.env.ATLAS_RENDER_SAMPLES || 12);
const WIDTH = 480;
const HEIGHT = 300;

function csvCell(value) {
  const text = String(value);
  return /[",\n]/.test(text) ? `"${text.replaceAll('"', '""')}"` : text;
}

function writeMarkdown(slug, results) {
  const ascending = [...results].sort((a, b) => a.meanMs - b.meanMs || a.id.localeCompare(b.id));
  const rank = new Map(ascending.map((item, index) => [item.id, index + 1]));
  const top = [...ascending].reverse().slice(0, 10);
  const columns = ["Rang", "ID", "Moy. ms/image", "SVG elements", "Flous (σ max)", "Dégradés", "Animés", "Ombres"];
  const lines = [
    `# Coût de rendu Chromium — ${slug}`,
    "",
    `Mesure: ${WIDTH}×${HEIGHT} px, Chromium headless; ${SAMPLE_COUNT} captures animées après 3 captures d’échauffement. Le temps moyen inclut la rasterisation/composition et la capture PNG à dimensions constantes. Mesure indicative de cette machine CI, sans temporisation artificielle entre images.`,
    "",
    "## Dix plus lourds",
    "",
    `| ${columns.join(" | ")} |`,
    `| ${columns.map(() => "---").join(" | ")} |`,
  ];
  for (const item of top) {
    lines.push(`| ${rank.get(item.id)} | ${item.id} — ${item.titleFr} | ${item.meanMs.toFixed(2)} | ${item.svgElements} | ${item.blurCount} (max ${item.maxBlurSigma}) | ${item.gradientCount} | ${item.animatedCount} | ${item.shadowCount} |`);
  }
  lines.push("", "## Classement complet (du plus rapide au plus lent)", "", `| ${columns.join(" | ")} |`, `| ${columns.map(() => "---").join(" | ")} |`);
  for (const item of ascending) {
    lines.push(`| ${rank.get(item.id)} | ${item.id} — ${item.titleFr} | ${item.meanMs.toFixed(2)} | ${item.svgElements} | ${item.blurCount} (max ${item.maxBlurSigma}) | ${item.gradientCount} | ${item.animatedCount} | ${item.shadowCount} |`);
  }
  lines.push("");
  return lines.join("\n");
}

async function loadFontCss() {
  const [regular, bold] = await Promise.all([
    fs.readFile(require.resolve("@fontsource/open-sans/files/open-sans-latin-400-normal.woff2")),
    fs.readFile(require.resolve("@fontsource/open-sans/files/open-sans-latin-700-normal.woff2")),
  ]);
  return `@font-face{font-family:AtlasOpenSans;font-style:normal;font-weight:400;src:url(data:font/woff2;base64,${regular.toString("base64")}) format("woff2")}@font-face{font-family:AtlasOpenSans;font-style:normal;font-weight:700;src:url(data:font/woff2;base64,${bold.toString("base64")}) format("woff2")}`;
}

async function main() {
  if (!Number.isInteger(SAMPLE_COUNT) || SAMPLE_COUNT < 5) throw new Error("ATLAS_RENDER_SAMPLES must be an integer >= 5");
  const domains = JSON.parse(await fs.readFile(path.join(ROOT, "catalog", "domains.json"), "utf8")).domains;
  const chromiumDir = path.dirname(require.resolve("@sparticuz/chromium"));
  const libDir = await inflate(path.resolve(chromiumDir, "../bin/al2023.tar.br"));
  process.env.LD_LIBRARY_PATH = [path.join(libDir, "lib"), process.env.LD_LIBRARY_PATH].filter(Boolean).join(path.delimiter);
  const fontCss = await loadFontCss();
  const browser = await puppeteer.launch({ args: chromium.args, executablePath: await chromium.executablePath(), headless: true });
  try {
    const page = await browser.newPage();
    await page.setViewport({ width: WIDTH, height: HEIGHT, deviceScaleFactor: 1, isMobile: false });
    await page.setDefaultTimeout(0);
    const allResults = [];
    for (const domain of domains) {
      const slug = domain.slug;
      const domainDir = path.join(ROOT, "domains", slug);
      const manifest = JSON.parse(await fs.readFile(path.join(domainDir, "manifest.json"), "utf8"));
      const results = [];
      for (const entry of manifest.holograms) {
        const metadata = JSON.parse(await fs.readFile(path.join(domainDir, entry.metadata), "utf8"));
        const svg = await fs.readFile(path.join(domainDir, entry.svg), "utf8");
        const html = `<!doctype html><html><head><meta charset="utf-8"><style>${fontCss}html,body{margin:0;padding:0;width:${WIDTH}px;height:${HEIGHT}px;overflow:hidden;background:transparent}body>svg{display:block;width:${WIDTH}px!important;height:${HEIGHT}px!important}svg text{font-family:AtlasOpenSans,Arial,Helvetica,sans-serif!important}</style></head><body>${svg}</body></html>`;
        await page.setContent(html, { waitUntil: "load" });
        await page.evaluate(async () => {
          await Promise.all([document.fonts.load('400 16px "AtlasOpenSans"'), document.fonts.load('700 16px "AtlasOpenSans"')]);
          await document.fonts.ready;
          await new Promise((resolve) => requestAnimationFrame(() => requestAnimationFrame(resolve)));
        });
        const structural = await page.evaluate(() => {
          const svgRoot = document.querySelector("svg");
          const blurs = [...svgRoot.querySelectorAll("feGaussianBlur")];
          const sigma = blurs.flatMap((el) => (el.getAttribute("stdDeviation") || "0").trim().split(/[\s,]+/).map(Number));
          return {
            svgElements: svgRoot.querySelectorAll("*").length,
            pathCount: svgRoot.querySelectorAll("path").length,
            filterCount: svgRoot.querySelectorAll("filter").length,
            blurCount: blurs.length,
            maxBlurSigma: sigma.length ? Math.max(...sigma) : 0,
            gradientCount: svgRoot.querySelectorAll("linearGradient,radialGradient").length,
            animatedCount: [...svgRoot.querySelectorAll("*")].filter((el) => el.classList.contains("atlas-motion")).length,
            shadowCount: svgRoot.querySelectorAll(".depth-ground-shadow").length,
            activeAnimationCount: document.getAnimations().filter((animation) => animation.playState === "running").length,
          };
        });
        if (structural.activeAnimationCount === 0) throw new Error(`${metadata.id}: no running CSS animation in benchmark fixture`);
        for (let i = 0; i < 3; i += 1) await page.screenshot({ type: "png", omitBackground: true });
        const times = [];
        for (let i = 0; i < SAMPLE_COUNT; i += 1) {
          const start = performance.now();
          await page.screenshot({ type: "png", omitBackground: true });
          times.push(performance.now() - start);
        }
        const meanMs = times.reduce((sum, value) => sum + value, 0) / times.length;
        const variance = times.reduce((sum, value) => sum + (value - meanMs) ** 2, 0) / times.length;
        const result = {
          domainId: domain.domain_id,
          slug,
          version: manifest.version,
          id: metadata.id,
          titleFr: metadata.title_fr,
          meanMs,
          standardDeviationMs: Math.sqrt(variance),
          sampleCount: SAMPLE_COUNT,
          width: WIDTH,
          height: HEIGHT,
          ...structural,
        };
        results.push(result);
        allResults.push(result);
        console.log(`${slug} ${metadata.id}: ${meanMs.toFixed(2)} ms/image (${structural.animatedCount} animated nodes, ${structural.gradientCount} gradients)`);
      }
      const csvHeader = ["domain_id", "slug", "version", "id", "title_fr", "mean_ms_per_image", "stddev_ms", "samples", "width", "height", "svg_elements", "paths", "filters", "gaussian_blurs", "max_blur_sigma", "gradients", "animated_elements", "shadows"];
      const csvRows = results.map((item) => [item.domainId, item.slug, item.version, item.id, item.titleFr, item.meanMs.toFixed(4), item.standardDeviationMs.toFixed(4), item.sampleCount, item.width, item.height, item.svgElements, item.pathCount, item.filterCount, item.blurCount, item.maxBlurSigma, item.gradientCount, item.animatedCount, item.shadowCount].map(csvCell).join(","));
      await fs.mkdir(OUTPUT_DIR, { recursive: true });
      await fs.writeFile(path.join(OUTPUT_DIR, `${slug}.csv`), [csvHeader.join(","), ...csvRows, ""].join("\n"));
      await fs.writeFile(path.join(OUTPUT_DIR, `${slug}.md`), writeMarkdown(slug, results));
      const summaryPath = process.env.GITHUB_STEP_SUMMARY;
      if (summaryPath) await fs.appendFile(summaryPath, `${writeMarkdown(slug, results)}\n`);
    }
    await fs.writeFile(path.join(OUTPUT_DIR, "all-domains.json"), JSON.stringify(allResults, null, 2) + "\n");
    console.log(`Benchmarked ${allResults.length} animated SVGs at ${WIDTH}x${HEIGHT}; reports written to ${OUTPUT_DIR}`);
  } finally {
    await browser.close();
  }
}

main().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});
