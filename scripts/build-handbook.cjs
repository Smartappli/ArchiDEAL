#!/usr/bin/env node
"use strict";

// Render trusted repository Markdown. No browser scripts or network dependencies
// are needed to read the resulting pages or view their Mermaid figures.
const fs = require("node:fs");
const path = require("node:path");
const {createRequire} = require("node:module");
const root = path.resolve(__dirname, "..");
const docs = path.join(root, "docs");
const output = path.join(root, "build", "IoARR");
const tools = createRequire(path.join(__dirname, "docs-tools", "package.json"));
const {chromium} = tools("playwright-core");
const md = tools("markdown-it")({html: false});
const escape = md.utils.escapeHtml;
const languages = {fr:"Français", en:"English", de:"Deutsch", nl:"Nederlands", es:"Español", pt:"Português"};
const labLabels = {
  fr:"TP interactifs", en:"Interactive labs", de:"Interaktive Übungen",
  nl:"Interactieve practica", es:"Prácticas interactivas", pt:"Exercícios interativos"
};
const htmlName = file => file.replace(/(^|\/)README\.md$/, "$1index.md").replace(/\.md$/, ".html");
const read = file => fs.readFileSync(path.join(docs, file), "utf8").replaceAll("\r\n", "\n");
const write = (file, text) => fs.writeFileSync(path.join(output, file), text);
const page = (lang, title, body, prefix) => `<!doctype html>
<html lang="${lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>${escape(title)} · IoARR</title>
  <link rel="stylesheet" href="${prefix}handbook.css">
</head>
<body>${body}</body>
</html>`;

async function renderLanguage(browser, lang) {
  fs.mkdirSync(path.join(output, lang), {recursive: true});
  const pages = fs.readdirSync(path.join(docs, lang)).filter(file => file.endsWith(".md"));
  const contents = pages.map(file => {
    const source = read(path.join(lang, file)).replace(/^\[!\[.*$/gm, "");
    return {source, title: source.split("\n")[0].slice(2), name: htmlName(file)};
  });
  const links = contents.filter(item => item.name !== "index.html").map(item =>
    `<a href="${item.name}">${escape(item.title)}</a>`).join("\n");
  for (const {source, title, name} of contents) {
    const tokens = md.parse(source, {});
    for (const [i, token] of tokens.entries()) {
      if (token.type === "fence" && token.info === "mermaid") {
        const [svg, text] = await browser.evaluate(async ([id, code]) => {
          const rendered = await mermaid.render(id, code);
          // Nonbreaking spaces before French punctuation become named HTML entities.
          const svg = rendered.svg.replaceAll("&nbsp;", "&#160;");
          const element = new DOMParser().parseFromString(svg, "image/svg+xml");
          if (element.querySelector("parsererror")) throw new Error(id + " invalid SVG");
          return [svg, Array.from(element.querySelectorAll("text"), el => el.textContent).join(" · ")];
        }, ["graph" + lang + i, token.content]);
        token.type = "html_block";
        token.content = `<figure role="img" aria-label="${escape(text || title)}">${svg}</figure>`;
      }
      for (const child of token.children || []) {
        if (child.type !== "link_open") continue;
        const href = child.attrGet("href");
        if (href.startsWith("../../")) {
          child.attrSet("href", "https://github.com/Smartappli/IoARR/blob/main/" + href.slice(6));
        } else if (href.startsWith("../index.html#")) {
          child.attrSet("href", href.replace("index.html", "lab.html"));
        } else if (href.endsWith(".md") && !href.includes("://")) {
          child.attrSet("href", htmlName(href));
        }
      }
    }
    const html = md.renderer.render(tokens, md.options, {});
    const menu = links.replace('href="' + name + '"', 'aria-current="page" href="' + name + '"');
    write(lang + "/" + name, page(lang, title, `
<header><a href="../index.html">IoARR</a><a href="index.html">${languages[lang]}</a></header>
<div class="layout"><nav>${menu}</nav><main>${html}</main></div>`, "../"));
  }
  console.log(lang, contents.length, "pages");
}

async function build() {
  if (!process.env.BROWSER_PATH) throw new Error("Set BROWSER_PATH to the Chromium executable.");
  fs.mkdirSync(output, {recursive:true});
  const instance = await chromium.launch({executablePath:process.env.BROWSER_PATH, headless:true});
  try {
    const browser = await instance.newPage();
    await browser.route("**/*", route => route.abort());
    await browser.setContent("<!doctype html><body></body>");
    await browser.addScriptTag({path:tools.resolve("mermaid/dist/mermaid.min.js")});
    await browser.evaluate(() => mermaid.initialize({
      startOnLoad:false, securityLevel:"strict", theme:"base", htmlLabels:false,
      flowchart:{curve:"basis"},
      themeVariables:{primaryColor:"#e1f3eb", primaryTextColor:"#12343d", lineColor:"#206354",
        primaryBorderColor:"#227862", fontFamily:"Arial"}
    }));
    for (const lang of Object.keys(languages)) await renderLanguage(browser, lang);
  } finally {
    await instance.close();
  }
  for (const file of ["lab.js","lab-data.js","lab.css","handbook.css"]) write(file, read(file));
  write("lab.html", read("index.html").replace("<body>", '<body data-guide-extension=".html">')
                                    .replaceAll("fr/README.md","fr/index.html")
                                    .replace('href="README.md"', 'href="index.html"'));
  const languagesHtml = Object.entries(languages).map(([code, language]) =>
    `<div lang="${code}">
      <a lang="${code}" href="${code}/index.html">${language} <span aria-hidden="true">→</span></a>
      <a href="lab.html#${code}/30-replay">${labLabels[code]}</a>
    </div>`).join("\n");
  write("index.html", page("en", "Internet of Animal Raising Research", `
    <main class="welcome"><h1>IoARR</h1>
    <p>Internet of Animal Raising Research</p>
    <section>${languagesHtml}</section></main>`, ""));
}

build().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
