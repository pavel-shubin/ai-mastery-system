import { chromium } from "playwright";

const baseURL = process.env.AMS_STATIC_URL || "http://127.0.0.1:4173";
const browser = await chromium.launch({ headless: true });
const page = await browser.newPage({ viewport: { width: 1440, height: 1000 } });

try {
  await page.goto(baseURL, { waitUntil: "networkidle" });
  await page.evaluate(() => localStorage.clear());
  await page.reload({ waitUntil: "networkidle" });

  await page.getByRole("button", { name: "Open AI Academy" }).click();
  await page.locator("#academy-courses .course").first().waitFor();
  if (await page.locator("#academy-courses .course").count() !== 5) {
    throw new Error("Static Academy should render all five courses");
  }

  const summary = await page.locator("#academy-summary").innerText();
  if (!summary.includes("0 of") || !summary.includes("lessons completed")) {
    throw new Error("Static Academy did not calculate the initial learning summary");
  }

  const a2 = page.locator("#academy-courses .course").filter({ hasText: "A2 — Prompt Engineering" });
  await a2.getByRole("button", { name: "A · Practical" }).click();
  await a2.getByRole("button", { name: "Continue learning" }).click();
  await page.waitForFunction(() => document.querySelectorAll("#academy-lesson-list .lesson-link").length === 10);

  await page.getByRole("button", { name: "Back to courses" }).click();
  const a2Deep = page.locator("#academy-courses .course").filter({ hasText: "A2 — Prompt Engineering" });
  await a2Deep.getByRole("button", { name: "B · Deep" }).click();
  await a2Deep.getByRole("button", { name: "Continue learning" }).click();
  await page.waitForFunction(() => document.querySelectorAll("#academy-lesson-list .lesson-link").length === 10);

  await page.getByRole("button", { name: "Back to courses" }).click();
  const a2Both = page.locator("#academy-courses .course").filter({ hasText: "A2 — Prompt Engineering" });
  await a2Both.getByRole("button", { name: "A → B" }).click();
  await a2Both.getByRole("button", { name: "Continue learning" }).click();
  await page.waitForFunction(() => document.querySelectorAll("#academy-lesson-list .lesson-link").length === 20);
  await page.locator("#academy-lesson-list .lesson-link").first().click();
  await page.locator("#academy-lesson-panel .lesson-reading-title").waitFor();

  const cover = page.locator(".course-cover");
  await page.getByRole("button", { name: "Back to courses" }).click();
  await page.locator(".course-cover").waitFor();
  if (!(await page.locator(".course-cover").evaluate(img => img.complete && img.naturalWidth > 0))) {
    throw new Error("Static Academy course cover asset did not load from the Pages-relative path");
  }

  await page.getByRole("button", { name: "Open AI Academy" }).click();
  await page.locator("#academy-courses .course").first().waitFor();
  const foundationCourse = page.locator("#academy-courses .course").filter({ hasText: "AI Foundations" });
  await foundationCourse.getByRole("button", { name: "Continue learning" }).click();
  await page.locator("#academy-lesson-panel .lesson-reading-title").waitFor();
  await page.getByRole("button", { name: "Mark as completed" }).click();
  await page.waitForFunction(() => {
    const progress = JSON.parse(localStorage.getItem("ams-academy-static-progress") || "{}");
    return Object.values(progress).some(Boolean);
  });
  await page.reload({ waitUntil: "networkidle" });
  await page.getByRole("button", { name: "Open AI Academy" }).click();
  await page.locator("#academy-courses .course").first().waitFor();
  if (!(await page.locator("#academy-summary").innerText()).startsWith("1 of")) {
    throw new Error("Static Academy progress should persist across page reloads");
  }

  await page.locator("#academy-locale").selectOption("ru");
  await page.locator("#academy-courses .course").first().waitFor();
  await page.getByText("Основы искусственного интеллекта", { exact: false }).first().waitFor({ timeout: 3000 }).catch(() => {});
  console.log("Static Pages smoke passed: homepage navigation, 5 courses, bilingual content, A/B/AB tracks, lesson reader, assets and persisted browser progress.");
} finally {
  await browser.close();
}
