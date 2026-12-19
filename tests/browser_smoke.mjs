import { chromium } from "playwright";

const baseURL = "http://127.0.0.1:8000";
const browser = await chromium.launch({ headless: true });
const page = await browser.newPage({ viewport: { width: 1440, height: 1000 } });

try {
  await page.goto(baseURL, { waitUntil: "networkidle" });
  await page.evaluate(() => {
    localStorage.setItem("ams-academy-locale", "en");
    localStorage.setItem("ams-academy-course-modes", JSON.stringify({}));
    localStorage.setItem("ams-academy-course-versions", JSON.stringify({}));
    localStorage.setItem("ams-academy-lesson-versions", JSON.stringify({}));
  });
  await page.reload({ waitUntil: "networkidle" });

  // Homepage service cards must open their corresponding implemented views.
  await page.getByRole("button", { name: "Open AI Academy" }).click();
  await page.locator("#academy-courses .course").first().waitFor();
  await page.getByRole("button", { name: "Overview" }).click();
  await page.getByRole("button", { name: "Open Prompt Lab" }).click();
  await page.locator("#prompts-view").waitFor({ state: "visible" });
  await page.locator("#prompt-list").waitFor();
  await page.getByRole("button", { name: "Overview" }).click();

  await page.locator('[data-view="academy"]').click();
  await page.locator("#academy-courses .course").first().waitFor();
  if (await page.locator("#academy-courses .course").count() !== 5) {
    throw new Error("Browser should render all five Academy courses");
  }

  const a2 = page.locator("#academy-courses .course").filter({ hasText: "A2 — Prompt Engineering" });
  await a2.getByRole("button", { name: "A · Practical" }).click();
  await a2.getByText("Stack A only").waitFor();
  await a2.getByRole("button", { name: "Continue learning" }).click();
  await page.locator("#academy-detail").waitFor({ state: "visible" });
  await page.locator("#academy-lesson-list .lesson-link").first().waitFor();
  await page.waitForFunction(() => document.querySelectorAll("#academy-lesson-list .lesson-link").length === 10);
  if (await page.locator("#academy-lesson-list .lesson-link").count() !== 10) {
    throw new Error("A-only mode should show ten lessons");
  }
  await page.getByRole("button", { name: "Back to courses" }).click();

  const a2Again = page.locator("#academy-courses .course").filter({ hasText: "A2 — Prompt Engineering" });
  await a2Again.getByRole("button", { name: "B · Deep" }).click();
  await a2Again.getByText("Stack B only").waitFor();
  await a2Again.getByRole("button", { name: "Continue learning" }).click();
  await page.locator("#academy-lesson-list .lesson-link").first().waitFor();
  await page.waitForFunction(() => document.querySelectorAll("#academy-lesson-list .lesson-link").length === 10);
  if (await page.locator("#academy-lesson-list .lesson-link").count() !== 10) {
    throw new Error("B-only mode should show ten lessons");
  }
  await page.getByRole("button", { name: "Back to courses" }).click();

  const a2Third = page.locator("#academy-courses .course").filter({ hasText: "A2 — Prompt Engineering" });
  await a2Third.getByRole("button", { name: "A → B" }).click();
  await a2Third.getByText("A → B · recommended").waitFor();
  await a2Third.getByRole("button", { name: "Continue learning" }).click();
  await page.locator("#academy-lesson-list .lesson-link").first().waitFor();
  await page.waitForFunction(() => document.querySelectorAll("#academy-lesson-list .lesson-link").length === 20);
  if (await page.locator("#academy-lesson-list .lesson-link").count() !== 20) {
    throw new Error("AB mode should show twenty lessons");
  }
  await page.getByRole("button", { name: "Back to courses" }).click();

  const a2Fourth = page.locator("#academy-courses .course").filter({ hasText: "A2 — Prompt Engineering" });
  await a2Fourth.getByRole("button", { name: "B → A" }).click();
  await a2Fourth.getByText("B → A").waitFor();
  await a2Fourth.getByRole("button", { name: "Continue learning" }).click();
  await page.locator("#academy-lesson-list .lesson-link").first().waitFor();
  await page.waitForFunction(() => document.querySelectorAll("#academy-lesson-list .lesson-link").length === 20);
  if (await page.locator("#academy-lesson-list .lesson-link").count() !== 20) {
    throw new Error("BA mode should show twenty lessons");
  }

  await page.locator("#academy-lesson-list .lesson-link").first().click();
  await page.locator("#academy-lesson-panel .lesson-reading-title").waitFor();
  await page.getByRole("button", { name: "Open full screen" }).click();
  await page.locator("#lesson-modal").waitFor({ state: "visible" });
  if (await page.locator("#lesson-toc-modal [data-heading-link]").count() === 0) {
    throw new Error("Lesson reader should generate a table of contents");
  }
  const firstTitle = await page.locator("#lesson-modal-body .lesson-reading-title").innerText();
  await page.locator("#lesson-modal").getByRole("button", { name: /Next lesson/ }).first().click();
  await page.waitForFunction(title => document.querySelector("#lesson-modal-body .lesson-reading-title")?.textContent !== title, firstTitle);
  await page.locator("#lesson-modal").getByRole("button", { name: /Previous lesson/ }).first().click();
  await page.waitForFunction(title => document.querySelector("#lesson-modal-body .lesson-reading-title")?.textContent === title, firstTitle);
  await page.locator("#lesson-modal-body").evaluate(el => {
    el.scrollTop = el.scrollHeight;
    el.dispatchEvent(new Event("scroll"));
  });
  await page.waitForFunction(() => Object.keys(localStorage).some(key => key.startsWith("ams-reading:en:")));
  await page.getByRole("button", { name: "Close lesson" }).click();
  await page.locator("#lesson-modal").waitFor({ state: "hidden" });

  await page.getByRole("button", { name: "Back to courses" }).click();
  const renderedContent = await page.evaluate(() => {
    const sample = [
      "> [!TIP] Browser smoke",
      "> Callout body",
      "",
      "```mermaid",
      "flowchart LR",
      "A[Input] --> B[Output]",
      "```"
    ].join("\n");
    const host = document.createElement("div");
    host.innerHTML = window.AMSContent.render(sample);
    return {
      callout: Boolean(host.querySelector(".ams-callout")),
      diagram: Boolean(host.querySelector(".ams-diagram-svg"))
    };
  });
  if (!renderedContent.callout || !renderedContent.diagram) {
    throw new Error("Browser renderer should display callouts and SVG diagrams");
  }

  await page.getByRole("button", { name: "Content templates" }).click();
  await page.locator("#content-template-select").waitFor();
  if (await page.locator("#content-template-select option").count() !== 7) {
    throw new Error("Expected seven editorial templates");
  }

  await page.locator("#theme-toggle").click();
  if (await page.locator("html").getAttribute("data-theme") !== "light") {
    throw new Error("Theme toggle did not switch to light mode");
  }

  await page.setViewportSize({ width: 390, height: 844 });
  const columns = await page.locator(".shell").evaluate(el => getComputedStyle(el).gridTemplateColumns);
  if (columns.trim().split(/\\s+/).length !== 1) {
    throw new Error("Mobile shell should collapse to one column");
  }

  console.log("Browser smoke tests passed: Academy, A/B/AB/BA modes, lesson reader/fullscreen, templates, theme and mobile layout.");
} finally {
  await browser.close();
}
