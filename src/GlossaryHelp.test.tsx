import { describe, expect, it, vi } from "vitest";
import { renderToStaticMarkup } from "react-dom/server";
import { GlossaryText } from "./GlossaryHelp";
import { glossaryIdForLabel } from "./glossary";

describe("inline glossary boundaries", () => {
  it("does not turn parts of longer words into glossary links", () => {
    const wrapper = document.createElement("div");
    wrapper.innerHTML = renderToStaticMarkup(
      <GlossaryText text="in within inside" termIds={[glossaryIdForLabel("in")!]} />,
    );
    expect(wrapper.textContent).toBe("in within inside");
    expect([...wrapper.querySelectorAll("button")].map((button) => button.textContent)).toEqual(["in"]);
  });

  it("prefers the whole precise label over its shorter overlapping labels", () => {
    const wrapper = document.createElement("div");
    wrapper.innerHTML = renderToStaticMarkup(<GlossaryText text="a non-finite verb; a finite verb" />);
    expect([...wrapper.querySelectorAll("button")].map((button) => button.textContent)).toEqual(["non-finite verb", "finite verb"]);
  });

  it("does not require RegExp lookbehind support", () => {
    const OriginalRegExp = globalThis.RegExp;
    const safariRegExp = function (pattern: string | RegExp, flags?: string) {
      if (typeof pattern === "string" && pattern.includes("(?<!")) {
        throw new SyntaxError("Invalid regular expression: lookbehind not supported");
      }
      return new OriginalRegExp(pattern, flags);
    } as unknown as RegExpConstructor;

    vi.stubGlobal("RegExp", safariRegExp);
    try {
      const wrapper = document.createElement("div");
      wrapper.innerHTML = renderToStaticMarkup(<GlossaryText text="non-finite verb" />);
      expect(wrapper.textContent).toBe("non-finite verb");
      expect([...wrapper.querySelectorAll("button")].map((button) => button.textContent)).toEqual(["non-finite verb"]);
    } finally {
      vi.unstubAllGlobals();
    }
  });
});
