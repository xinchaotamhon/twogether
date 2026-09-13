import { expect, test } from "@playwright/test";

test("keeps English Core compact and opens full content only for editing", async ({ page }) => {
  await page.goto("/");
  await page.getByTestId("learner-choice-hiep").click();
  await page.getByTestId("nav-cards").click();

  await expect(page.locator(".library-results-bar")).toContainText("334");
  await page.getByLabel("Bộ thẻ").selectOption("collection-english-core-04");
  await expect(page.locator(".compact-card-row")).toHaveCount(9);
  await expect(page.getByText(/Tense định vị quanh mốc nói/)).toHaveCount(0);

  await page.getByTestId("library-row-core-en-25").getByRole("button", { name: /Sửa thẻ/ }).click();
  await expect(page.getByRole("textbox", { name: "Câu hỏi", exact: true })).toHaveValue(/Tense, aspect và modality/);
  await expect(page.getByLabel("Đáp án ngắn")).toHaveValue(/Tense định vị quanh mốc nói/);
  await page.getByRole("dialog").getByRole("button", { name: "Đóng" }).click();

  await page.getByTestId("nav-map").click({ force: true });
  await page.getByRole("button", { name: "Học bộ Meaning → Clause, 8 thẻ" }).click();
  await expect(page.getByTestId("map-study-overlay")).toBeVisible();
});
