import { chromium } from "playwright";

const baseURL = process.env.AMS_STATIC_URL || "http://127.0.0.1:4173";
const browser = await chromium.launch({ headless: true });
const page = await browser.newPage({ viewport: { width: 1440, height: 1000 } });

try {
  await page.goto(baseURL, { waitUntil: "networkidle" });
  await page.evaluate(() => { localStorage.clear(); localStorage.setItem("ams-academy-locale", "en"); });
  await page.reload({ waitUntil: "networkidle" });
  if (await page.locator("#system-status").innerText() !== "Academy available") {
    throw new Error("Static Pages status should reflect Academy availability");
  }
  if (await page.getByRole("button", { name: "Open Prompt Lab" }).count() !== 0 || !(await page.locator('[data-view="prompts"]').isDisabled())) {
    throw new Error("Prompt Lab must be clearly local-only in the static Pages build");
  }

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
  await page.waitForFunction(() => {
    const detail = document.querySelector("#academy-detail");
    const bounds = detail?.getBoundingClientRect();
    return bounds && bounds.top >= -5 && bounds.top < window.innerHeight * 0.5;
  });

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

  const reader = page.locator("#academy-lesson-panel");
  const panelHeight = await page.locator(".lesson-panel-reader").evaluate(el => ({
    actual: el.getBoundingClientRect().height,
    computed: parseFloat(getComputedStyle(el).height),
    expected: (window.innerHeight - 230) * 1.5
  }));
  if (Math.abs(panelHeight.actual - panelHeight.expected) > 1 ||
      Math.abs(panelHeight.computed - panelHeight.expected) > 1) {
    throw new Error(
      "Lesson reader panel's rendered height must be 1.5 times its previous viewport-based height " +
      `(rendered=${panelHeight.actual}px, computed=${panelHeight.computed}px, expected=${panelHeight.expected}px)`
    );
  }
  const firstLessonTitle = await reader.locator(".lesson-reading-title").innerText();
  const progressBar = reader.locator(".lesson-reading-progress");
  const articleText = reader.locator(".lesson-content");
  const layoutCheck = await page.evaluate(() => {
    const progress = document.querySelector("#academy-lesson-panel .lesson-reading-progress");
    const article = document.querySelector("#academy-lesson-panel .lesson-content");
    const progressRect = progress.getBoundingClientRect();
    const articleRect = article.getBoundingClientRect();
    return {
      position: getComputedStyle(progress).position,
      fontSize: parseFloat(getComputedStyle(article).fontSize),
      noOverlap: progressRect.bottom <= articleRect.top
    };
  });
  if (layoutCheck.position !== "relative" || !layoutCheck.noOverlap || layoutCheck.fontSize < 18) {
    throw new Error("Reading progress must stay outside article text and article typography must be at least 18px");
  }
  await reader.locator(".lesson-next-top").click();
  await page.waitForFunction(title => document.querySelector("#academy-lesson-panel .lesson-reading-title")?.textContent !== title, firstLessonTitle);
  const secondLessonTitle = await reader.locator(".lesson-reading-title").innerText();
  await reader.locator(".lesson-next-bottom").click();
  await page.waitForFunction(title => document.querySelector("#academy-lesson-panel .lesson-reading-title")?.textContent !== title, secondLessonTitle);
  await reader.getByRole("button", { name: "Open full screen" }).click();
  await page.locator("#lesson-modal-body .lesson-next-bottom").waitFor();
  const modalTitle = await page.locator("#lesson-modal-body .lesson-reading-title").innerText();
  await page.locator("#lesson-modal-body .lesson-next-bottom").click();
  await page.waitForFunction(title => document.querySelector("#lesson-modal-body .lesson-reading-title")?.textContent !== title, modalTitle);
  await page.keyboard.press("Escape");

  const cover = page.locator(".course-cover");
  await page.getByRole("button", { name: "Back to courses" }).click();
  await page.locator(".course-cover").waitFor();
  if (!(await page.locator(".course-cover").evaluate(img => img.complete && img.naturalWidth > 0))) {
    throw new Error("Static Academy course cover asset did not load from the Pages-relative path");
  }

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

  const englishTitle = await page.locator("#academy-courses .course h3").first().innerText();
  await page.locator("#academy-locale").selectOption("ru");
  await page.waitForFunction(title => document.querySelector("#academy-courses .course h3")?.textContent !== title, englishTitle);
  console.log("Static Pages smoke passed: homepage navigation, 5 courses, bilingual content, A/B/AB tracks, lesson reader, assets and persisted browser progress.");
} finally {
  await browser.close();
}
