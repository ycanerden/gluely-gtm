// Optional contributor test. Playwright and its WebKit binary are development tools only.
const assert = require("node:assert/strict");
const { readFileSync } = require("node:fs");
const path = require("node:path");
const test = require("node:test");
const { webkit } = require("playwright");

test("rapid changes preserve the last campaign link and the next install tab", async (t) => {
  const pageSource = readFileSync(path.resolve(__dirname, "../DEMO.html"), "utf8");
  const browser = await webkit.launch();
  t.after(() => browser.close());
  const page = await browser.newPage({ reducedMotion: "reduce" });
  page.setDefaultTimeout(5000);
  const errors = [];
  page.on("pageerror", (e) => errors.push(e.message));

  // Exercise an HTTPS origin without a web server or external traffic.
  const site = "https://gluely.example/";
  await page.route("**/*", (route) => {
    if (route.request().isNavigationRequest() && route.request().url().startsWith(site)) {
      return route.fulfill({ contentType: "text/html; charset=utf-8", body: pageSource });
    }
    errors.push("Unexpected request to " + route.request().url());
    return route.abort();
  });
  await page.goto(site);
  assert.match(await page.locator("#turnPrompt").innerText(), /^\/gtm /);
  await page.click("#pickCodex");
  await page.waitForURL(site + "#demo/codex/brief");
  for (const step of ["audience", "drafts", "cutoff", "handoff"]) {
    await page.click("#nextTurn");
    await page.waitForURL(site + "#demo/codex/" + step);
    assert.match(await page.locator("#turnPrompt").innerText(), /^\$gtm /);
  }
  await page.reload();
  await page.locator("#downloadReview").waitFor();
  const [download] = await Promise.all([page.waitForEvent("download"), page.click("#downloadReview")]);
  assert.equal(download.suggestedFilename(), "handoff-excerpt.json");
  const packet = JSON.parse(readFileSync(await download.path(), "utf8"));
  assert.deepEqual(packet.packet.map(row => row.id), ["alder", "cedar"]);
  assert.match(packet.status, /HUMAN REVIEW ONLY/);
  assert.equal(packet.signal_days, 14);
  await page.click('[data-view="wave"]');
  await page.locator("#wave").waitFor();

  await page.evaluate(() => {
    const replace = history.replaceState.bind(history);
    window.testWrites = 0;
    history.replaceState = (...args) => {
      window.testWrites++;
      return replace(...args);
    };
    const rows = [...document.querySelectorAll(".row")];
    for (let i = 0; i < 320; i++) rows[i % rows.length].click();
    document.querySelector("#challenge").click();
  });
  await page.waitForURL(site + "#wave/14/75/birch");
  assert.match(await page.locator("#details").innerText(), /9 days past the 14-day cutoff/);

  await page.evaluate(() => {
    document.querySelector('[data-id="maple"]').click();
    location.hash = "install";
  });
  await page.locator("#installCode").waitFor();
  await page.evaluate(() => {
    const tabs = [...document.querySelectorAll("[data-host]")];
    for (let i = 0; i < 150; i++) tabs[i % tabs.length].click();
    document.querySelector('[data-host="claude"]').click();
  });
  await page.waitForURL(site + "#install/claude");
  assert.ok((await page.evaluate(() => window.testWrites)) < 100);
  await page.reload();
  assert.equal(await page.locator("#installCode").textContent(), "/plugin install ycanerden/gluely-gtm");
  assert.deepEqual(errors, []);
});
