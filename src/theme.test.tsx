import { describe, expect, it, beforeEach } from "vitest";
import { act } from "react";
import { createRoot } from "react-dom/client";
import { ThemeProvider, ThemeToggleButton, useTheme } from "./App";

(globalThis as unknown as { IS_REACT_ACT_ENVIRONMENT?: boolean }).IS_REACT_ACT_ENVIRONMENT = true;

describe("Theme system", () => {
  beforeEach(() => {
    localStorage.clear();
    delete document.documentElement.dataset.theme;
    const meta = document.querySelector('meta[name="theme-color"]');
    if (meta) meta.remove();
  });

  it("defaults to light theme when no storage preference exists", async () => {
    const container = document.createElement("div");
    document.body.appendChild(container);
    const root = createRoot(container);

    function TestComponent() {
      const { theme } = useTheme();
      return <span data-testid="theme-val">{theme}</span>;
    }

    await act(async () => {
      root.render(
        <ThemeProvider>
          <TestComponent />
        </ThemeProvider>,
      );
    });

    const themeVal = container.querySelector('[data-testid="theme-val"]');
    expect(themeVal?.textContent).toBe("light");
    expect(document.documentElement.dataset.theme).toBe("light");

    await act(async () => {
      root.unmount();
    });
    container.remove();
  });

  it("restores dark theme from localStorage", async () => {
    localStorage.setItem("twogether.theme", "dark");
    const container = document.createElement("div");
    document.body.appendChild(container);
    const root = createRoot(container);

    function TestComponent() {
      const { theme } = useTheme();
      return <span data-testid="theme-val">{theme}</span>;
    }

    await act(async () => {
      root.render(
        <ThemeProvider>
          <TestComponent />
        </ThemeProvider>,
      );
    });

    const themeVal = container.querySelector('[data-testid="theme-val"]');
    expect(themeVal?.textContent).toBe("dark");
    expect(document.documentElement.dataset.theme).toBe("dark");

    const meta = document.querySelector('meta[name="theme-color"]');
    expect(meta?.getAttribute("content")).toBe("#161513");

    await act(async () => {
      root.unmount();
    });
    container.remove();
  });

  it("toggles theme when ThemeToggleButton is clicked", async () => {
    const container = document.createElement("div");
    document.body.appendChild(container);
    const root = createRoot(container);

    await act(async () => {
      root.render(
        <ThemeProvider>
          <ThemeToggleButton />
        </ThemeProvider>,
      );
    });

    const button = container.querySelector("button");
    expect(button).not.toBeNull();
    expect(button?.textContent).toBe("🌙");
    expect(document.documentElement.dataset.theme).toBe("light");

    await act(async () => {
      button?.click();
    });

    expect(button?.textContent).toBe("☀️");
    expect(document.documentElement.dataset.theme).toBe("dark");
    expect(localStorage.getItem("twogether.theme")).toBe("dark");

    const meta = document.querySelector('meta[name="theme-color"]');
    expect(meta?.getAttribute("content")).toBe("#161513");

    await act(async () => {
      button?.click();
    });

    expect(button?.textContent).toBe("🌙");
    expect(document.documentElement.dataset.theme).toBe("light");
    expect(localStorage.getItem("twogether.theme")).toBe("light");
    expect(meta?.getAttribute("content")).toBe("#f3eee5");

    await act(async () => {
      root.unmount();
    });
    container.remove();
  });
});
