"use strict";

const byId = id => document.getElementById(id);
const languages = Array.from(byId("lang").options, option => option.value);
const ids = Object.keys(practice.labs);
const extension = document.body.dataset.guideExtension || ".md";
const answers = new Map();
const allCases = ids.reduce((n, id) => n + practice.labs[id].cases.length, 0);
let lang, index, current;
const local = items => items[languages.indexOf(lang)].replaceAll("~", "");
const label = key => local(practice.labels[key]);
const entry = (id, n) => answers.get(id + "/" + n);
const solved = id => practice.labs[id].cases.filter((_, n) => entry(id, n)?.correct).length;
const caseName = n => label("case") + " " + String.fromCharCode(65 + n);

function updateProgress() {
  const count = ids.reduce((n, id) => n + solved(id), 0);
  byId("score").textContent = label("score") + " · " + count + " / " + allCases;
  byId("progress").max = allCases;
  byId("progress").value = count;
  byId("progress").setAttribute("aria-label", label("score"));
  ids.forEach((id, i) => {
    byId("count-" + i).textContent = solved(id) + "/" + practice.labs[id].cases.length;
  });
  const complete = solved(current) === practice.labs[current].cases.length;
  byId("solution").hidden = !complete;
  byId("feedback").textContent = complete ? label("yes") + " ✓" : "";
}

function mark(input, answer) {
  const symbol = input.nextElementSibling;
  symbol.textContent = answer?.correct === true ? "✓" : answer?.correct === false ? "×" : "";
  symbol.className = answer?.correct ? "valid" : "invalid";
  input.setAttribute("aria-invalid", String(answer?.correct === false));
}

function render() {
  const [locale, page] = location.hash.slice(1).split("/");
  lang = languages.includes(locale) ? locale : "fr";
  index = Math.max(0, ids.indexOf(page));
  current = ids[index];
  const {params, cases} = practice.labs[current];
  document.documentElement.lang = lang;
  byId("lang").value = lang;
  for (const id of ["skip","languageLabel","kicker","title","intro","save","check","solutionTitle","guide","privacy"]) {
    byId(id).textContent = label(id);
  }
  byId("home").href = lang + (extension === ".html" ? "/index.html" : "/README.md");
  byId("guide").href = lang + "/" + current + extension;
  byId("next").textContent = label(index === ids.length - 1 ? "back" : "next") + " →";
  byId("position").textContent = String(index + 1).padStart(2, "0") + " / " + ids.length;
  for (const [i, id] of ["heading","scenario","goal",null,"why","extra"].entries()) {
    if (id) byId(id).textContent = local(params[i]);
  }
  document.title = local(params[0]) + " · IoARR";
  byId("menu").replaceChildren();
  ids.forEach((id, i) => {
    const link = document.createElement("a");
    link.href = "#" + lang + "/" + id;
    link.textContent = (i + 1) + ". " + local(practice.labs[id].params[0]).split(" · ").pop();
    if (current === id) link.setAttribute("aria-current", "page");
    const count = document.createElement("span");
    count.id = "count-" + i;
    link.append(count);
    byId("menu").append(link);
  });
  const legend = document.createElement("legend");
  legend.textContent = local(params[3]);
  byId("cases").replaceChildren(legend);
  cases.forEach(([example], n) => {
    const row = document.createElement("label");
    row.className = "row";
    const text = document.createElement("code");
    text.textContent = example;
    const input = document.createElement("input");
    input.type = "number";
    input.min = "0";
    input.step = "1";
    input.required = true;
    input.setAttribute("aria-label", caseName(n) + " · " + example);
    input.value = entry(current, n)?.value ?? "";
    input.addEventListener("input", () => {
      answers.set(current + "/" + n, {value: input.value});
      mark(input);
      updateProgress();
    });
    row.append(String.fromCharCode(65 + n), text, input, document.createElement("b"));
    mark(input, entry(current, n));
    byId("cases").append(row);
  });
  updateProgress();
}

byId("form").addEventListener("submit", event => {
  event.preventDefault();
  document.querySelectorAll("#cases input").forEach((input, n) => {
    const correct = input.valueAsNumber === practice.labs[current].cases[n][1];
    const answer = {value: input.value, correct};
    answers.set(current + "/" + n, answer);
    mark(input, answer);
  });
  updateProgress();
  if (byId("solution").hidden) byId("feedback").textContent = label("again");
});
byId("lang").addEventListener("change", event => {
  location.hash = event.target.value + "/" + current;
});
byId("next").addEventListener("click", () => {
  location.hash = lang + "/" + ids[(index + 1) % ids.length];
});
byId("save").addEventListener("click", () => {
  const lines = ["# IoARR · " + label("title"), "", byId("score").textContent];
  for (const id of ids) {
    const lab = practice.labs[id];
    lines.push("", "## " + local(lab.params[0]), "", local(lab.params[2]), "");
    lab.cases.forEach(([example], n) => {
      const result = entry(id, n);
      const status = result?.correct ? label("yes") : label("pending");
      lines.push("- " + caseName(n) + " · " + example + " → " + (result?.value || "…") + " · " + status);
    });
    if (solved(id) === lab.cases.length) lines.push("", local(lab.params[4]));
  }
  const link = document.createElement("a");
  link.href = URL.createObjectURL(new Blob([lines.join("\n") + "\n"], {type:"text/markdown;charset=utf-8"}));
  link.download = "IoARR-" + lang + ".md";
  link.click();
  setTimeout(() => URL.revokeObjectURL(link.href), 1000);
});
window.addEventListener("hashchange", () => {
  const focus = document.activeElement !== byId("lang");
  render();
  if (focus) byId("exercise").focus();
});
render();
