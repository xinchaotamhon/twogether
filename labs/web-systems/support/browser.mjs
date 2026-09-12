import fs from "node:fs";
import path from "node:path";
import { chromium } from "@playwright/test";

function resolveChromiumExecutable() {
  const candidates = [
    process.env.TWOGATHER_CHROME_PATH,
    process.env.PLAYWRIGHT_CHROME_PATH,
    process.env.LOCALAPPDATA && path.join(process.env.LOCALAPPDATA, "ms-playwright", "chromium-1223", "chrome-win64", "chrome.exe"),
    "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
  ].filter(Boolean);
  return candidates.find((candidate) => fs.existsSync(candidate));
}

export function launchLabBrowser() {
  const executablePath = resolveChromiumExecutable();
  return chromium.launch(executablePath ? { headless: true, executablePath } : { headless: true });
}
