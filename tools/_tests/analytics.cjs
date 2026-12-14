// Exercise the website's consent controls without loading external scripts.
const assert = require("node:assert/strict");
const { readFileSync } = require("node:fs");
const { join } = require("node:path");
const { test } = require("node:test");
const { runInNewContext } = require("node:vm");

const sourcePath = join(__dirname, "../../docs/theme/analytics.js");
const source = readFileSync(sourcePath, "utf8");
const template = readFileSync(join(__dirname, "../../docs/theme/main.html"), "utf8");
const analytics = "G-TEST123456";
const goatcounter = "https://little-makers-lab.goatcounter.com/count";
const root = "https://borda.github.io/Little-Makers-Lab/";
const page = `${root}cs/search/`;
const disabled = `ga-disable-${analytics}`;
const advertising = ["ad_storage", "ad_user_data", "ad_personalization"];

function openPage({
  choices = new Map(), blockRead = false, blockWrite = false,
  dataset = {},
} = {}) {
  const scripts = [];
  const hits = [];
  const download = {
    dataset: { goatcounterClick: "download/cs/chapter-structures", goatcounterTitle: "Stavby" },
    addEventListener(event, callback) { assert.equal(event, "click"); this.click = callback; },
  };
  const reloads = [];
  const listeners = new Map();
  const buttons = new Map(["accept", "reject"].map(choice => [`[data-${choice}]`, {
    // Neither choice is selected on the first visit.
    attributes: new Map([["aria-pressed", template.match(new RegExp(`data-${choice} aria-pressed="(true|false)"`))[1]]]),
    setAttribute(name, value) { this.attributes.set(name, value); },
  }]));
  buttons.set("[data-dismiss]", {});
  const panel = {
    focus() {},
    dataset: { analytics, root, ...dataset },
    hidden: true,
    querySelector(selector) { return buttons.get(selector); },
  };
  const settings = { hidden: true, setAttribute() {} };
  const browser = {
    setTimeout(callback, delay) { browser.timer = { callback, delay }; },
    clearTimeout() {},
    URL,
    async fetch(url, options) {
      hits.push({ url: new URL(url), options });
    },
    document: {
      title: "Vyhledávání",
      querySelectorAll(selector) {
        assert.equal(selector, "[data-goatcounter-click]");
        return [download];
      },
      querySelector(selector) { return selector === "[data-analytics]" ? panel : settings; },
      referrer: `${root}cs/?referrer-secret#referrer-fragment`,
      cookie: "",
      createElement(tag) {
        assert.equal(tag, "script");
        return { dataset: {} };
      },
      head: { append(script) {
        scripts.push(script.src);
      } },
    },
    localStorage: {
      getItem(key) {
        if (blockRead) throw new Error("Local storage cannot be read");
        return choices.get(key) ?? null;
      },
      setItem(key, value) {
        if (blockWrite) throw new Error("Local storage cannot be written");
        choices.set(key, String(value));
      },
      removeItem(key) { choices.delete(key); },
    },
    location: {
      href: `${page}?q=search-secret#page-fragment`,
      reload() { reloads.push(browser[disabled]); },
    },
    addEventListener(event, listener) { listeners.set(event, listener); },
  };
  browser.window = browser;
  runInNewContext(source, browser, { filename: sourcePath });

  return {
    browser, panel, scripts, hits, download, reloads, listeners, settings,
    accept: buttons.get("[data-accept]"),
    reject: buttons.get("[data-reject]"),
  };
}

test("analytics loads once after opt-in and strips private URL details", () => {
  const { browser, panel, scripts, accept } = openPage();
  assert.equal(panel.hidden, false);
  assert.deepEqual(scripts, []);
  accept.onclick();
  accept.onclick();
  assert.deepEqual(scripts, [`https://www.googletagmanager.com/gtm.js?id=${analytics}`]);
  assert.equal(accept.attributes.get("aria-pressed"), "true");

  const commands = Array.from(browser.dataLayer, item => Array.from(item));
  const start = commands.findIndex(([type]) => type === "js");
  assert.ok(start >= 0, "Google tag must be initialized");
  const setup = commands.slice(0, start);
  const consent = Object.assign({}, ...setup
    .filter(([type]) => type === "consent").map(([, , values]) => values));
  assert.ok(setup.some(([type, action, values]) =>
    type === "consent" && action === "update" && values.analytics_storage === "granted"));
  for (const key of advertising) {
    assert.equal(consent[key], "denied");
    assert.ok(commands.every(([, , values]) => values?.[key] !== "granted"));
  }
  const settings = Object.assign({}, ...setup.filter(([type]) => type === "set").map(([, values]) => values));
  assert.equal(settings.page_location, page);
  assert.equal(settings.cookie_expires, 0);
  assert.equal(settings.allow_google_signals, false);
  assert.doesNotMatch(JSON.stringify({ scripts, commands }), /search-secret|page-fragment|referrer-secret|referrer-fragment/);
});

test("declining before opt-in keeps analytics unloaded", () => {
  const choices = new Map();
  const dataset = { goatcounter };
  const { reject, reloads, scripts } = openPage({ choices, dataset });
  reject.onclick();
  assert.equal(reject.attributes.get("aria-pressed"), "true");
  assert.deepEqual(scripts, []);
  assert.deepEqual(reloads, []);
  assert.deepEqual(openPage({ choices, dataset }).scripts, []);
});

test("GoatCounter receives only the page or download fields after consent", () => {
  const { scripts, hits, download, accept, reject } = openPage({ dataset: { goatcounter } });
  assert.deepEqual(scripts, []);
  assert.deepEqual(hits, []);
  accept.onclick();
  accept.onclick();
  assert.deepEqual(scripts, [`https://www.googletagmanager.com/gtm.js?id=${analytics}`]);
  assert.equal(hits.length, 1);
  download.click();
  assert.equal(hits.length, 2);
  for (const { url, options } of hits) {
    assert.equal(url.origin + url.pathname, goatcounter);
    assert.equal(options.referrerPolicy, "no-referrer");
    assert.equal(options.credentials, "omit");
    assert.equal(url.searchParams.has("q"), false);
    assert.doesNotMatch(url.href, /secret|fragment/);
  }
  assert.equal(hits[0].url.searchParams.get("p"), "/Little-Makers-Lab/cs/search/");
  assert.equal(hits[0].url.searchParams.has("e"), false);
  assert.equal(hits[1].url.searchParams.get("p"), download.dataset.goatcounterClick);
  assert.equal(hits[1].url.searchParams.get("e"), "1");
  assert.equal(hits[1].url.searchParams.get("t"), "Stavby");
  reject.onclick();
  download.click();
  assert.equal(hits.length, 2);
});

test("adding GoatCounter requires fresh consent from an existing GA4 session", () => {
  const choices = new Map();
  openPage({ choices }).accept.onclick();
  const { scripts, hits, accept } = openPage({ choices, dataset: { goatcounter } });
  assert.deepEqual(hits, []);
  assert.deepEqual(scripts, []);
  assert.equal(accept.attributes.get("aria-pressed"), "false");
  accept.onclick();
  assert.equal(scripts.length, 1);
  assert.equal(hits.length, 1);
});

test("GoatCounter can run alone and stops reporting paths on withdrawal", () => {
  const choices = new Map();
  const dataset = { analytics: "", goatcounter };
  const { browser, panel, scripts, hits, accept, reject, reloads } = openPage({ choices, dataset });
  assert.equal(panel.hidden, false);
  assert.deepEqual(scripts, []);
  accept.onclick();
  assert.deepEqual(scripts, []);
  assert.equal(hits.length, 1);
  assert.equal(browser.dataLayer, undefined);
  assert.equal(openPage({ choices, dataset }).hits.length, 1);

  reject.onclick();
  assert.equal(openPage({ choices, dataset }).hits.length, 0);
  assert.equal(reloads.length, 1);
  assert.deepEqual(openPage({ choices, dataset }).scripts, []);
});

test("withdrawal disables analytics before reload and persists when returning", () => {
  const choices = new Map();
  const { accept, reject, reloads } = openPage({ choices });
  accept.onclick();
  const returning = openPage({ choices });
  assert.equal(returning.scripts.length, 1, "An accepted session survives navigation");
  reject.onclick();
  assert.deepEqual(reloads, [true], "Set the opt-out flag before reloading");
  assert.deepEqual(openPage({ choices }).scripts, []);
});

test("a restored page observes withdrawal made since it was cached", () => {
  const choices = new Map();
  const cached = openPage({ choices });
  cached.accept.onclick();
  openPage({ choices }).reject.onclick();
  cached.listeners.get("pageshow")({ persisted: true });
  assert.equal(cached.browser[disabled], true);
  assert.deepEqual(cached.reloads, [true]);
  assert.equal(cached.scripts.length, 1);
});

for (const [operation, blocked] of [["read", { blockRead: true }], ["written", { blockWrite: true }]]) {
  test(`analytics stays unloaded when local storage cannot be ${operation}`, () => {
    const { scripts, accept } = openPage(blocked);
    if (accept.onclick) accept.onclick();
    assert.deepEqual(scripts, []);
  });
}

for (const action of ["accept", "reject"]) {
  test(`${action} is remembered for one year and can be reopened in the footer`, () => {
    const choices = new Map();
    const first = openPage({ choices });
    const start = new Date();
    first[action].onclick();
    assert.equal(first.panel.hidden, true);
    const [key, value] = [...choices][0];
    const record = JSON.parse(value);
    const end = new Date();
    assert.ok(record.expires >= start.setUTCFullYear(start.getUTCFullYear() + 1));
    assert.ok(record.expires <= end.setUTCFullYear(end.getUTCFullYear() + 1));
    const next = openPage({ choices });
    assert.equal(next.panel.hidden, true);
    assert.equal(next.settings.hidden, false);
    assert.equal(next.scripts.length, action === "accept" ? 1 : 0);
    assert.equal(choices.get(key), value);
    next.settings.onclick();
    assert.equal(next.panel.hidden, false);
    assert.equal(next[action].attributes.get("aria-pressed"), "true");
    choices.set(key, JSON.stringify({ ...record, expires: Date.now() - 1 }));
    const expired = openPage({ choices });
    assert.equal(expired.panel.hidden, false);
    assert.deepEqual(expired.scripts, []);
    assert.ok(next.browser.timer.delay <= 2147483647);
    next.browser.timer.callback();
    assert.equal(next.panel.hidden, false);
    assert.equal(next.reloads.length, action === "accept" ? 1 : 0);
  });
}

test("tabs observe opt-in and withdrawal for both providers", () => {
  const options = { choices: new Map(), dataset: { goatcounter } };
  const other = openPage(options);
  const first = openPage(options);
  first.accept.onclick();
  const key = [...options.choices.keys()][0];
  other.listeners.get("storage")({ key });
  assert.equal(other.hits.length, 1);
  assert.equal(other.scripts.length, 1);
  first.reject.onclick();
  other.listeners.get("storage")({ key });
  other.download.click();
  assert.equal(other.hits.length, 1);
  assert.deepEqual(other.reloads, [true]);
});

test("clearing site data or corrupting the choice never grants consent", () => {
  const choices = new Map();
  const tab = openPage({ choices });
  tab.accept.onclick();
  const key = [...choices.keys()][0];
  choices.clear();
  tab.listeners.get("storage")({ key: null });
  assert.equal(tab.panel.hidden, false);
  assert.deepEqual(tab.reloads, [true]);
  choices.set(key, "{");
  const next = openPage({ choices });
  assert.equal(next.panel.hidden, false);
  assert.deepEqual(next.scripts, []);
});

test("withdrawal removes an old grant even when a new write fails", () => {
  const choices = new Map();
  openPage({ choices }).accept.onclick();
  const tab = openPage({ choices, blockWrite: true });
  tab.reject.onclick();
  assert.deepEqual(tab.reloads, [true]);
  assert.deepEqual(openPage({ choices }).scripts, []);
});

test("dismissing the banner does not save a decision or start either provider", () => {
  const choices = new Map();
  const tab = openPage({ choices, dataset: { goatcounter } });
  tab.panel.querySelector("[data-dismiss]").onclick();
  assert.equal(tab.panel.hidden, true);
  assert.equal(choices.size, 0);
  assert.equal(tab.scripts.length + tab.hits.length, 0);
  tab.settings.onclick();
  assert.equal(tab.panel.hidden, false);
});
