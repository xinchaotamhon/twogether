import { describe, expect, it } from "vitest";
import { buildKnowledgeFramework, COMMON_SYSTEM_ID } from "./knowledgeFramework";
import type { ConceptNode } from "./types";

const node = (id: string): ConceptNode => ({
  id,
  kind: "branch",
  title: id,
  purpose: id,
  status: "published",
  source_refs: ["test"],
  maintainer: "hiep",
});

describe("shared-principle knowledge framework", () => {
  it("anchors English and Web Systems below reusable principles", () => {
    const result = buildKnowledgeFramework(
      [node("core-en-module-01"), node("web-system-root"), node("web-react")],
      [{ from: "web-system-root", to: "web-react", type: "part_of" }],
    );
    expect(result.nodes.some((candidate) => candidate.id === COMMON_SYSTEM_ID)).toBe(true);
    expect(result.edges).toContainEqual({
      from: "twogether-common-representation",
      to: "twogether-domain-english",
      type: "part_of",
    });
    expect(result.edges).toContainEqual({
      from: "twogether-common-boundary",
      to: "web-system-root",
      type: "part_of",
    });
    expect(result.edges).toContainEqual({
      from: "twogether-common-state",
      to: "web-system-root",
      type: "applies_to",
    });
  });

  it("does not invent a physics prerequisite or discard original DAG edges", () => {
    const original = { from: "web-system-root", to: "web-react", type: "part_of" as const };
    const result = buildKnowledgeFramework([node("web-system-root"), node("web-react")], [original]);
    expect(result.edges).toContainEqual(original);
    expect(result.nodes.some((candidate) => /physics|vật lý/iu.test(`${candidate.id} ${candidate.title}`))).toBe(false);
  });

  it("anchors AI Agent to shared lenses without inventing a common-root prerequisite", () => {
    const result = buildKnowledgeFramework([node("ai-language-vs-program")], []);

    expect(result.edges).toContainEqual({
      from: "twogether-common-transformation",
      to: "twogether-domain-ai-agent",
      type: "part_of",
    });
    expect(result.edges).toContainEqual({
      from: "twogether-domain-ai-agent",
      to: "ai-language-vs-program",
      type: "part_of",
    });
    expect(result.edges).toContainEqual({
      from: "twogether-common-feedback",
      to: "twogether-domain-ai-agent",
      type: "applies_to",
    });
    expect(result.edges).not.toContainEqual({
      from: COMMON_SYSTEM_ID,
      to: "ai-language-vs-program",
      type: "prerequisite",
    });
  });
});
