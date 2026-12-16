"use strict";

const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const {fileURLToPath, pathToFileURL} = require("node:url");
const {chromium} = require("playwright-core");

const root = path.resolve(__dirname, "../..");
const folder = path.join(root, "build", "IoARR");
const local = (...parts) => pathToFileURL(path.join(folder, ...parts)).href;
const source = fs.readFileSync(path.join(root, "docs", "lab-data.js"), "utf8");
const {labs} = JSON.parse(source.trim().replace("const practice = ", "").slice(0, -1));

async function checkPages(page, lang) {
  const sources = fs.readdirSync(path.join(root, "docs", lang)).filter(f => f.endsWith(".md"));
  for (const file of sources) {
    await page.goto(local(lang, file === "README.md" ? "index.html" : file.replace(/\.md$/, ".html")));
    const errors = await page.evaluate(() => {
      const bad = [];
      if (document.documentElement.scrollWidth > innerWidth) bad.push("page overflows");
      if (!document.querySelector("h1")) bad.push("missing heading");
      for (const figure of document.querySelectorAll("figure")) {
        const rect = figure.querySelector("svg")?.getBoundingClientRect();
        if (!rect?.width || !rect.height) bad.push("empty diagram");
      }
      return bad;
    });
    assert.deepEqual(errors, [], lang + "/" + file);
    const links = await page.evaluate(() => Array.from(document.links, a => a.href));
    for (const link of links.filter(url => url.startsWith("file:"))) {
      assert(fs.existsSync(fileURLToPath(link)), link);
    }
  }
  return sources.length;
}

async function checkLabs(page, lang, languageIndex) {
  await page.goto(local("lab.html") + "#" + lang + "/" + Object.keys(labs)[0]);
  await page.reload();
  await page.waitForFunction(value => document.documentElement.lang === value, lang);
  assert.equal(await page.locator("#home").getAttribute("href"), lang + "/index.html");
  let total = 0;
  for (const [id, lab] of Object.entries(labs)) {
    await page.locator('nav a[href="#' + lang + '/' + id + '"]').click();
    await page.waitForFunction(title => document.title.startsWith(title), lab.params[0][languageIndex]);
    assert.equal(await page.locator("#guide").getAttribute("href"), lang + "/" + id + ".html");
    const inputs = page.locator("#cases input");
    for (const [index, [, value]] of lab.cases.entries()) {
      await inputs.nth(index).fill(String(value + 1));
    }
    await page.locator("#check").click();
    assert.equal(await page.locator('[aria-invalid="true"]').count(), lab.cases.length);
    for (const [index, [, value]] of lab.cases.entries()) {
      await inputs.nth(index).fill(String(value));
    }
    await page.locator("#check").click();
    assert(await page.locator("#solution").isVisible());
    total += lab.cases.length;
    assert.equal(await page.locator("progress").evaluate(el => el.value), total);
    assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
  }
  const [book] = await Promise.all([page.waitForEvent("download"), page.locator("#save").click()]);
  assert.equal(book.suggestedFilename(), "IoARR-" + lang + ".md");
  assert(fs.readFileSync(await book.path(), "utf8").includes(total + " / " + total));
  return total;
}

async function verify() {
  const browser = await chromium.launch({executablePath: process.env.BROWSER_PATH});
  try {
    const page = await browser.newPage({offline: true});
    page.setDefaultTimeout(10000);
    const errors = [];
    page.on("pageerror", error => errors.push(error.message));
    await page.goto(local("index.html"));
    const langs = await page.locator("a[lang]").evaluateAll(links => links.map(a => a.lang));
    assert.deepEqual(langs, ["fr", "en", "de", "nl", "es", "pt"]);
    for (const [index, lang] of langs.entries()) {
      await page.setViewportSize({width: index % 2 ? 375 : 1280, height: 840});
      await page.goto(local("index.html"));
      const card = page.locator('div[lang="' + lang + '"] a');
      assert.equal(await card.first().getAttribute("href"), lang + "/index.html");
      assert.equal(await card.last().getAttribute("href"), "lab.html#" + lang + "/30-replay");
      assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
      const pages = await checkPages(page, lang);
      const answers = await checkLabs(page, lang, index);
      await page.locator("#lang").selectOption(langs[(index + 1) % langs.length]);
      await page.waitForFunction(old => document.documentElement.lang !== old, lang);
      assert.equal(await page.locator("progress").evaluate(el => el.value), answers);
      console.log(lang, pages, "pages,", answers, "answers and notebook checked offline");
    }
    assert.deepEqual(errors, []);
  } finally {
    await browser.close();
  }
}

verify().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
