import assert from "node:assert/strict";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { launchLabBrowser } from "../support/browser.mjs";
import { closeServer, startStaticServer } from "../support/static-server.mjs";

const root = path.dirname(fileURLToPath(import.meta.url));
const { origin, server } = await startStaticServer(root);
const browser = await launchLabBrowser();

try {
  const page = await browser.newPage({ viewport: { width: 390, height: 844 } });
  await page.goto(`${origin}/index.html`);
  const title = page.locator("#task-title");
  const submit = page.locator("button[type=submit]");
  await submit.click();
  assert.equal(await title.evaluate((element) => element.validity.valueMissing), true);
  assert.equal(await page.locator("#task-list li").count(), 0);

  await title.fill("Read the contract");
  await submit.click();
  assert.equal(await page.locator("#task-list li").count(), 1);
  assert.equal(await page.locator("#task-list li").textContent(), "Read the contract");
  assert.match(await page.locator("#form-status").textContent(), /Added 1 task/);
  assert.equal(await page.evaluate(() => document.activeElement?.id), "task-title");

  await title.press("Tab");
  assert.equal(await page.evaluate(() => document.activeElement?.tagName), "BUTTON");
  console.log("browser-form keyboard/validation/dom checks: pass");
} finally {
  await browser.close();
  await closeServer(server);
}
