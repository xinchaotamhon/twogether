import type { ConceptEdge, ConceptNode } from "./types";

export const COMMON_SYSTEM_ID = "twogether-common-system";

const FRAMEWORK_NODES: readonly ConceptNode[] = [
  {
    id: COMMON_SYSTEM_ID,
    kind: "trunk",
    title: "Mô hình một hệ thống",
    purpose: "Nhìn một điều qua input, trạng thái, biến đổi, output và feedback để có thể dự đoán nó.",
    status: "framework",
    source_refs: ["60-Decisions/ADR-0023-universal-principles-and-web-systems-core.md"],
    maintainer: "hiep",
  },
  {
    id: "twogether-common-representation",
    kind: "branch",
    title: "Biểu diễn & thông tin",
    purpose: "Một ý có thể được mã hóa thành câu, ký hiệu, object, JSON, BSON hay giao diện.",
    status: "framework",
    source_refs: ["60-Decisions/ADR-0023-universal-principles-and-web-systems-core.md"],
    maintainer: "hiep",
  },
  {
    id: "twogether-common-transformation",
    kind: "branch",
    title: "Biến đổi & quy tắc",
    purpose: "Theo dõi cách input được biến thành output bằng grammar, function, reducer hay pipeline.",
    status: "framework",
    source_refs: ["60-Decisions/ADR-0023-universal-principles-and-web-systems-core.md"],
    maintainer: "hiep",
  },
  {
    id: "twogether-common-state",
    kind: "branch",
    title: "Trạng thái, định danh & thời gian",
    purpose: "Hỏi điều gì đang được giữ, cái gì vẫn là cùng một thực thể và nó thay đổi khi nào.",
    status: "framework",
    source_refs: ["60-Decisions/ADR-0023-universal-principles-and-web-systems-core.md"],
    maintainer: "hiep",
  },
  {
    id: "twogether-common-boundary",
    kind: "branch",
    title: "Ranh giới & hợp đồng",
    purpose: "Mỗi nơi hai phần gặp nhau cần đầu vào, đầu ra, quyền sở hữu và điều kiện đúng rõ ràng.",
    status: "framework",
    source_refs: ["60-Decisions/ADR-0023-universal-principles-and-web-systems-core.md"],
    maintainer: "hiep",
  },
  {
    id: "twogether-common-constraints",
    kind: "branch",
    title: "Ràng buộc & đánh đổi",
    purpose: "Không gian, thời gian, bộ nhớ, độ tin cậy và độ phức tạp buộc ta phải chọn.",
    status: "framework",
    source_refs: ["60-Decisions/ADR-0023-universal-principles-and-web-systems-core.md"],
    maintainer: "hiep",
  },
  {
    id: "twogether-common-feedback",
    kind: "branch",
    title: "Phản hồi & bằng chứng",
    purpose: "Kết quả, lỗi, đo lường và kiểm thử cho biết mô hình trong đầu có khớp thực tế hay không.",
    status: "framework",
    source_refs: ["60-Decisions/ADR-0023-universal-principles-and-web-systems-core.md"],
    maintainer: "hiep",
  },
];

const FRAMEWORK_EDGES: readonly ConceptEdge[] = FRAMEWORK_NODES
  .filter((node) => node.id !== COMMON_SYSTEM_ID)
  .map((node) => ({ from: COMMON_SYSTEM_ID, to: node.id, type: "part_of" }));

const DOMAIN_DEFINITIONS = [
  {
    id: "twogether-domain-english",
    title: "Tiếng Anh",
    purpose: "Dùng biểu diễn và quy tắc để tạo nghĩa, dựng câu và giao tiếp trong tình huống mới.",
    anchorId: "twogether-common-representation",
    matches: (nodeId: string) => nodeId.startsWith("core-en-"),
  },
  {
    id: "twogether-domain-react-legacy",
    title: "React · nguồn nháp cũ",
    purpose: "Nhánh lịch sử cho nội dung React cũ; kiến thức Web Systems mới đi theo luồng end-to-end.",
    anchorId: "twogether-common-transformation",
    matches: (nodeId: string) => nodeId.startsWith("core-react-"),
  },
  {
    id: "twogether-domain-ai-agent",
    title: "AI Agent",
    purpose: "Dùng các lăng kính hệ thống để hiểu model, tool, state, boundary, evidence và mức tự chủ có giới hạn.",
    anchorId: "twogether-common-transformation",
    matches: (nodeId: string) => nodeId.startsWith("ai-"),
  },
] as const;

function edgeKey(edge: ConceptEdge): string {
  return `${edge.from}\u0000${edge.to}\u0000${edge.type}`;
}

/** Adds one reusable principle trunk while retaining every content DAG relation. */
export function buildKnowledgeFramework(
  nodes: readonly ConceptNode[],
  edges: readonly ConceptEdge[],
): { nodes: ConceptNode[]; edges: ConceptEdge[] } {
  const projectedNodes = nodes.map((node) => ({ ...node }));
  const projectedEdges = edges.map((edge) => ({ ...edge }));
  const nodeIds = new Set(projectedNodes.map((node) => node.id));
  const edgeKeys = new Set(projectedEdges.map(edgeKey));

  const addNode = (node: ConceptNode) => {
    if (nodeIds.has(node.id)) return;
    projectedNodes.push({ ...node });
    nodeIds.add(node.id);
  };
  const addEdge = (edge: ConceptEdge) => {
    if (!nodeIds.has(edge.from) || !nodeIds.has(edge.to) || edgeKeys.has(edgeKey(edge))) return;
    projectedEdges.push({ ...edge });
    edgeKeys.add(edgeKey(edge));
  };

  FRAMEWORK_NODES.forEach(addNode);
  FRAMEWORK_EDGES.forEach(addEdge);

  for (const domain of DOMAIN_DEFINITIONS) {
    const members = nodes.filter((node) => domain.matches(node.id));
    if (!members.length) continue;
    const memberIds = new Set(members.map((node) => node.id));
    const hasParentInDomain = new Set(
      edges
        .filter((edge) =>
          (edge.type === "part_of" || edge.type === "prerequisite")
          && memberIds.has(edge.from)
          && memberIds.has(edge.to),
        )
        .map((edge) => edge.to),
    );
    addNode({
      id: domain.id,
      kind: "root",
      title: domain.title,
      purpose: domain.purpose,
      status: "framework",
      source_refs: ["docs/KNOWLEDGE_GRAPH.md"],
      maintainer: "hiep",
    });
    addEdge({ from: domain.anchorId, to: domain.id, type: "part_of" });
    members
      .filter((node) => !hasParentInDomain.has(node.id))
      .forEach((node) => addEdge({ from: domain.id, to: node.id, type: "part_of" }));
  }

  if (nodeIds.has("twogether-domain-english")) {
    ["twogether-common-transformation", "twogether-common-state", "twogether-common-boundary", "twogether-common-constraints", "twogether-common-feedback"]
      .forEach((from) => addEdge({ from, to: "twogether-domain-english", type: "applies_to" }));
  }

  if (nodeIds.has("web-system-root")) {
    addEdge({ from: "twogether-common-boundary", to: "web-system-root", type: "part_of" });
    ["twogether-common-representation", "twogether-common-transformation", "twogether-common-state", "twogether-common-constraints", "twogether-common-feedback"]
      .forEach((from) => addEdge({ from, to: "web-system-root", type: "applies_to" }));
  }

  if (nodeIds.has("twogether-domain-ai-agent")) {
    ["twogether-common-representation", "twogether-common-state", "twogether-common-boundary", "twogether-common-constraints", "twogether-common-feedback"]
      .forEach((from) => addEdge({ from, to: "twogether-domain-ai-agent", type: "applies_to" }));
  }

  return { nodes: projectedNodes, edges: projectedEdges };
}
