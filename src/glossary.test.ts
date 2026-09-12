import { describe, expect, it, vi } from "vitest";
import { GLOSSARY_TERMS, glossaryTermsFor, glossaryTermsInText } from "./glossary";

describe("English Core glossary", () => {
  it("explains finite and non-finite verbs in Vietnamese", () => {
    const terms = glossaryTermsFor(["finite-verb", "non-finite-verb"]);

    expect(terms).toHaveLength(2);
    expect(terms[0].meaningVi.toLowerCase()).toContain("hữu hạn");
    expect(terms[1].meaningVi.toLowerCase()).toContain("không hữu hạn");
    expect(terms.every((term) => term.explanation && term.example && term.whyItMatters)).toBe(true);
  });

  it("discovers precise terms in every content field even when an old ref is missing", () => {
    expect(
      glossaryTermsInText("The subject carries tense; walking is a non-finite verb.").map(
        (term) => term.id,
      ),
    ).toEqual(expect.arrayContaining(["non-finite-verb", "subject", "tense"]));
    expect(glossaryTermsInText("A subjective opinion").map((term) => term.id)).not.toContain("subject");
  });

  it("discovers terms without requiring RegExp lookbehind or lookahead", () => {
    const NativeRegExp = globalThis.RegExp;
    vi.stubGlobal("RegExp", function compatibleRegExp(pattern: string | RegExp, flags?: string) {
      const source = typeof pattern === "string" ? pattern : pattern.source;
      if (source.includes("(?<!") || source.includes("(?=")) {
        throw new Error("lookaround is unsupported (simulated old iOS Safari)");
      }
      return new NativeRegExp(pattern, flags);
    } as unknown as typeof RegExp);

    try {
      expect(glossaryTermsInText("The subject carries tense; walking is a non-finite verb.").map((term) => term.id)).toEqual(
        expect.arrayContaining(["non-finite-verb", "subject", "tense"]),
      );
    } finally {
      vi.unstubAllGlobals();
    }
  });

  it("makes the Web Systems vocabulary explainable in Vietnamese", () => {
    const terms = glossaryTermsFor(["web-boundary", "web-state", "web-event-loop"]);
    expect(terms).toHaveLength(3);
    expect(terms.every((term) => term.status === "published" && term.meaningVi && term.example && term.whyItMatters)).toBe(true);
    expect(new Set(GLOSSARY_TERMS.map((term) => term.id)).size).toBe(GLOSSARY_TERMS.length);
  });
});
