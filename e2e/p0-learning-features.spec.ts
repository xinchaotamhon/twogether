import { expect, test } from "@playwright/test";

test.describe("Twogether local learning features", () => {
  test("lets a learner choose one of ten compact English Core decks", async ({
    page,
  }) => {
    await page.goto("/");
    await page.getByTestId("learner-choice-hiep").click();
    await expect(page.getByTestId("nav-study")).toHaveCount(0);
    await page.getByRole("button", { name: "Học bộ Meaning → Clause, 8 thẻ" }).click();
    await expect(page.getByTestId("card-jump-range")).toHaveAttribute("max", "8");
    await page.getByRole("button", { name: "Đóng flashcard và trở lại cây" }).click();
    await page.getByRole("button", { name: "Học bộ Verb Architecture, 9 thẻ" }).click();
    await expect(page.getByTestId("card-jump-range")).toHaveAttribute("max", "9");
  });

  test("opens the local authoring view and keeps new content as draft", async ({
    page,
  }) => {
    await page.goto("/");
    await page.getByTestId("learner-choice-hoang").click();
    await page.getByTestId("nav-cards").click();
    await page.getByRole("button", { name: /Thẻ mới/ }).click();
    await page
      .getByRole("textbox", { name: "Câu hỏi", exact: true })
      .fill("Vì sao một nguyên lý cần có boundary?");
    await page
      .getByLabel("Đáp án ngắn")
      .fill("Để biết khi nào không nên áp dụng máy móc.");
    await page.getByRole("button", { name: "Lưu bản nháp" }).click();
    await expect(page.getByText(/Đã lưu bản nháp/)).toBeVisible();
    await page.getByRole("searchbox", { name: "Tìm thẻ" }).fill("Vì sao một nguyên lý cần có boundary?");
    await expect(page.locator(".compact-card-row.draft")).toHaveCount(1);
  });

  test("can add a draft branch to the knowledge graph", async ({ page }) => {
    await page.goto("/");
    await page.getByTestId("learner-choice-hiep").click();
    await page.getByTestId("nav-cards").click();
    await page.locator(".library-tools > summary").click();
    await page.locator(".graph-authoring > summary").click();
    await page.getByLabel("Tên nhánh").fill("Component boundaries");
    await page.getByRole("button", { name: "Thêm nhánh draft" }).click({ force: true });
    await expect(page.getByText(/Đã thêm nhánh/)).toBeVisible();
  });

  test("keeps glossary help and reveals a worked transfer answer only after the main attempt", async ({
    page,
  }) => {
    await page.goto("/");
    await page.getByTestId("learner-choice-hiep").click();
    await page.getByTestId("nav-cards").click();
    await expect(page.locator(".library-results-bar")).toContainText("368");
    await page.getByTestId("nav-map").click({ force: true });
    await page.getByRole("button", { name: "Học bộ Expanding the Clause, 9 thẻ" }).click();
    await page.getByTestId("card-jump-range").fill("4");
    await expect(page.getByTestId("reveal-panel")).toHaveCount(0);

    await page.locator(".study-face-front .glossary-inline").first().click();
    await expect(page.getByTestId("glossary-dialog")).toBeVisible();
    await expect(page.getByTestId("glossary-dialog")).toContainText(
      "VÌ SAO CẦN BIẾT",
    );
    await page
      .getByRole("button", { name: "Đóng giải thích thuật ngữ" })
      .click({ force: true });
    await page.getByRole("button", { name: /Đã thử/ }).click({ force: true });
    await expect(page.getByTestId("reveal-panel")).toBeVisible();
    await expect(page.getByText("DỄ NHẦM")).toHaveCount(0);
    await expect(page.locator(".answer-block .glossary-inline").first()).toBeVisible();
    await expect(page.locator(".why-block .glossary-inline").first()).toBeVisible();
    await page.getByRole("tab", { name: "Tình huống mới" }).click();
    await expect(page.locator(".transfer-page .glossary-inline").first()).toBeVisible();
    await expect(page.getByTestId("transfer-answer")).toBeVisible();
    await page.getByTestId("transfer-answer").locator(".glossary-inline").first().click();
    await expect(page.getByTestId("glossary-dialog")).toBeVisible();
  });

  test("publishes all 81 coursebook cards and reserves review for future true lexemes", async ({
    page,
  }) => {
    await page.goto("/");
    await page.getByTestId("learner-choice-hiep").click();
    await page.getByTestId("nav-cards").click();
    await expect(page.locator(".library-results-bar")).toContainText("368");
    await page.getByLabel("Bộ thẻ").selectOption("collection-empower-vocabulary-focus");
    await expect(page.locator(".compact-card-row")).toHaveCount(7);
    await expect(page.getByText("Duyệt và đưa vào cây")).toHaveCount(0);
    await page.getByTestId("library-row-coursebook-a2-vocab-03").getByRole("button", { name: /Sửa thẻ/ }).click();
    await expect(page.getByRole("dialog")).toBeVisible();
    await expect(page.getByLabel("Thuật ngữ có thể bấm để hiểu")).toHaveValue(/collocation/);
    await page.getByRole("dialog").getByRole("button", { name: "Đóng" }).click();
    await page.locator(".library-tools > summary").click();
    await expect(page.getByTestId("vocabulary-review-summary")).toHaveText("19 từ mới thực sự chờ duyệt");
    await page.getByLabel("Bộ thẻ").selectOption("all");
    await page.locator(".library-filter-grid select").nth(1).selectOption("review");
    await expect(page.locator(".library-results-bar")).toContainText("19");
    await expect(page.getByTestId("vocabulary-review-row-lexeme-review-001-furthermore")).toBeVisible();
    await expect(page.locator(".vocabulary-review-row")).toHaveCount(18);
    await page.getByRole("button", { name: "Sau →" }).click();
    await expect(page.getByTestId("vocabulary-review-row-lexeme-review-019-see-yourself-as")).toBeVisible();
    await expect(page.locator(".vocabulary-review-row")).toHaveCount(1);
    await page.getByTestId("nav-map").click();
    await page.getByRole("button", { name: "Học bộ Empower · Từ vựng trong ngữ cảnh, 7 thẻ" }).click();
    await expect(page.getByTestId("map-study-overlay")).toContainText("Empower · Từ vựng trong ngữ cảnh");
  });

  test("shows the owner-approved beginner Core as the official editable curriculum", async ({ page }) => {
    await page.goto("/");
    await page.getByTestId("learner-choice-hiep").click();
    await page.getByTestId("nav-cards").click();
    await page.getByLabel("Bộ thẻ").selectOption("collection-english-core-02");
    await expect(page.locator(".compact-card-row")).toHaveCount(9);
    await expect(page.getByText("THỬ CHUYỂN SANG TÌNH HUỐNG MỚI")).toHaveCount(0);
    await page.getByTestId("library-row-core-en-bridge-02").getByRole("button", { name: /Sửa thẻ/ }).click();
    await expect(page.getByRole("dialog")).toBeVisible();
    await expect(page.getByLabel("Thử chuyển sang tình huống mới")).not.toHaveValue("");
  });

  test("publishes all 19 common spoken vocabulary cards into published study collection", async ({ page }) => {
    await page.goto("/");
    await page.getByTestId("learner-choice-hiep").click();
    await page.getByTestId("nav-cards").click();
    await page.getByLabel("Bộ thẻ").selectOption("collection-english-spoken-vocabulary");
    await expect(page.locator(".library-results-bar")).toContainText("19");
    await expect(page.locator(".compact-card-row")).toHaveCount(18);
    await page.getByRole("button", { name: "Sau →" }).click();
    await expect(page.locator(".compact-card-row")).toHaveCount(1);
    await page.getByTestId("library-row-spoken-vocab-19-see-yourself-as").getByRole("button", { name: /Sửa thẻ/ }).click();
    await expect(page.getByRole("dialog")).toBeVisible();
    await expect(page.getByRole("dialog")).toContainText("see yourself as");
    await page.getByRole("dialog").getByRole("button", { name: "Đóng" }).click();
  });
});
