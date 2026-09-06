import { useMemo, useState } from "react";
import {
  Background,
  Controls,
  Handle,
  MiniMap,
  Position,
  ReactFlow,
  getBezierPath,
  type Edge as FlowEdge,
  type EdgeProps,
  type Node as FlowNode,
  type NodeProps,
} from "@xyflow/react";
import "@xyflow/react/dist/style.css";
import type { CardCollection } from "./featureTypes";
import { projectKnowledgeLayout, UNIVERSAL_ROOT_ID } from "./knowledgeTreeLayout";
import type { Card, ConceptEdge, ConceptNode, LearnerSnapshot } from "./types";

type DisplayNode = Pick<ConceptNode, "id" | "title" | "purpose" | "status"> & {
  kind: ConceptNode["kind"] | "universal";
  virtual?: boolean;
};
interface Progress { count: number; published: number; stable: number; percent: number }
interface KnowledgeNodeData extends Record<string, unknown> {
  displayNode: DisplayNode;
  progress: Progress;
  collection?: CardCollection;
  availableCount: number;
  sessionOnly: boolean;
  onStartCollection: (collection: CardCollection) => void;
  onInspect: (nodeId: string) => void;
}
type KnowledgeFlowNode = FlowNode<KnowledgeNodeData, "knowledge">;
type KnowledgeFlowEdge = FlowEdge<{ relation: string }, "knowledge">;

const UNIVERSAL_ROOT: DisplayNode = {
  id: UNIVERSAL_ROOT_ID,
  kind: "universal",
  title: "Bản chất chung",
  purpose: "Mọi nhánh bắt đầu từ điều đã hiểu, đi qua cơ chế và ranh giới rồi mở sang tình huống mới.",
  status: "framework",
  virtual: true,
};

const DOMAIN_DEFINITIONS = [
  {
    id: "twogether-domain-english",
    title: "Tiếng Anh",
    purpose: "Từ cách tạo nghĩa và dựng câu đến giao tiếp, phát âm, từ vựng và những nhánh mở rộng sau này.",
    matches: (nodeId: string) => nodeId.startsWith("core-en-"),
  },
  {
    id: "twogether-domain-react",
    title: "React",
    purpose: "Từ mô hình giao diện theo trạng thái đến component, dữ liệu, hiệu năng và kiến trúc ứng dụng.",
    matches: (nodeId: string) => nodeId.startsWith("core-react-"),
  },
] as const;

function addDomainBranches(nodes: ConceptNode[], edges: ConceptEdge[]) {
  const projectedNodes = [...nodes];
  const projectedEdges = [...edges];
  for (const domain of DOMAIN_DEFINITIONS) {
    const members = nodes.filter((node) => domain.matches(node.id));
    if (!members.length) continue;
    const memberIds = new Set(members.map((node) => node.id));
    const hasParentInDomain = new Set(
      edges
        .filter((edge) =>
          (edge.type === "part_of" || edge.type === "prerequisite") &&
          memberIds.has(edge.from) &&
          memberIds.has(edge.to),
        )
        .map((edge) => edge.to),
    );
    projectedNodes.push({
      id: domain.id,
      kind: "root",
      title: domain.title,
      purpose: domain.purpose,
      status: "framework",
      source_refs: ["docs/KNOWLEDGE_GRAPH.md"],
      maintainer: "hiep",
    });
    members
      .filter((node) => !hasParentInDomain.has(node.id))
      .forEach((node) => projectedEdges.push({ from: domain.id, to: node.id, type: "part_of" }));
  }
  return { nodes: projectedNodes, edges: projectedEdges };
}

function addCollectionBranches(nodes: ConceptNode[], edges: ConceptEdge[], collections: CardCollection[]) {
  const projectedNodes = [...nodes];
  const projectedEdges = [...edges];
  const existingNodeIds = new Set(nodes.map((node) => node.id));
  const collectionByNodeId = new Map<string, CardCollection>();

  collections.forEach((collection) => {
    const rootId = collection.rootNodeId;
    if (rootId && existingNodeIds.has(rootId) && !collectionByNodeId.has(rootId)) {
      collectionByNodeId.set(rootId, collection);
      return;
    }
    const collectionNodeId = `twogether-collection-${collection.id}`;
    projectedNodes.push({
      id: collectionNodeId,
      kind: "leaf",
      title: collection.title,
      purpose: collection.description,
      status: collection.status,
      source_refs: ["collection-workspace:p0"],
      maintainer: "hiep",
    });
    collectionByNodeId.set(collectionNodeId, collection);
    if (rootId && existingNodeIds.has(rootId)) {
      projectedEdges.push({ from: rootId, to: collectionNodeId, type: "part_of" });
    }
  });

  return { nodes: projectedNodes, edges: projectedEdges, collectionByNodeId };
}

const treeKindLabels: Record<DisplayNode["kind"], string> = {
  universal: "Gốc chung",
  root: "Miền kiến thức",
  trunk: "Thân nguyên lý",
  branch: "Cành kiến thức",
  leaf: "Lá ứng dụng",
};

function KnowledgeNode({ data }: NodeProps<KnowledgeFlowNode>) {
  const { displayNode: node, progress, collection, availableCount, sessionOnly, onStartCollection, onInspect } = data;
  const content = <>
    <span className="node-kind">{treeKindLabels[node.kind]}</span>
    <strong>{node.title}</strong>
    {!sessionOnly && <span className="tree-node-meter" aria-hidden="true"><i style={{ width: `${progress.percent}%` }} /></span>}
    <span className="tree-node-progress">
      {collection && availableCount
        ? `Học · ${availableCount} thẻ`
        : collection
          ? `${progress.count} thẻ từ mới đang chờ duyệt`
          : progress.count
            ? sessionOnly ? `${progress.published} thẻ học ngay` : `${progress.stable}/${progress.count} thẻ đã bền`
            : "Nơi kiến thức mới có thể bám vào"}
    </span>
  </>;

  return <div data-testid={`tree-node-${node.id}`} className={`flow-knowledge-node ${node.kind}${collection ? " is-studyable" : ""}`}>
    <Handle type="source" position={Position.Top} isConnectable={false} className="knowledge-handle" />
    {collection && availableCount > 0
      ? <button type="button" className="flow-knowledge-node-action nodrag nopan" onClick={() => onStartCollection(collection)} aria-label={`Học bộ ${collection.title}, ${availableCount} thẻ`}>{content}</button>
      : <div className="flow-knowledge-node-static">{content}</div>}
    {!node.virtual && <button type="button" className="flow-knowledge-node-info nodrag nopan" onClick={() => onInspect(node.id)} aria-label={`Xem liên kết của ${node.title}`}>i</button>}
    <Handle type="target" position={Position.Bottom} isConnectable={false} className="knowledge-handle" />
  </div>;
}

function KnowledgeEdge({ id, sourceX, sourceY, targetX, targetY, sourcePosition, targetPosition }: EdgeProps<KnowledgeFlowEdge>) {
  const [path] = getBezierPath({ sourceX, sourceY, targetX, targetY, sourcePosition, targetPosition });
  return <path id={id} data-testid="tree-link" className="flow-knowledge-edge growth" d={path} fill="none" />;
}
const nodeTypes = { knowledge: KnowledgeNode };
const edgeTypes = { knowledge: KnowledgeEdge };

export function KnowledgeMap({
  nodes,
  edges,
  cards,
  collections,
  snapshot,
  sessionOnly = false,
  onStartCollection,
}: {
  nodes: ConceptNode[];
  edges: ConceptEdge[];
  cards: Card[];
  collections: CardCollection[];
  snapshot: LearnerSnapshot;
  sessionOnly?: boolean;
  onStartCollection: (collection: CardCollection) => void;
}) {
  const [inspectedNodeId, setInspectedNodeId] = useState<string | null>(null);
  const phoneInitialView = typeof window !== "undefined" && window.matchMedia("(max-width: 560px)").matches;
  const domainProjection = useMemo(() => addDomainBranches(nodes, edges), [nodes, edges]);
  const projection = useMemo(() => addCollectionBranches(domainProjection.nodes, domainProjection.edges, collections), [collections, domainProjection]);
  const displayNodes: DisplayNode[] = useMemo(() => [UNIVERSAL_ROOT, ...projection.nodes], [projection.nodes]);
  const layout = useMemo(() => projectKnowledgeLayout(projection.nodes, projection.edges), [projection]);
  const collectionByRootNode = projection.collectionByNodeId;
  const labelFor = (id: string) => displayNodes.find((node) => node.id === id)?.title ?? id;
  const visualChildren = useMemo(() => {
    const result = new Map<string, string[]>();
    layout.skeletonEdges.forEach((edge) => result.set(edge.from, [...(result.get(edge.from) ?? []), edge.to]));
    return result;
  }, [layout.skeletonEdges]);
  const descendants = (id: string) => {
    const found = new Set<string>();
    const pending = [id];
    while (pending.length) {
      const next = pending.shift()!;
      if (found.has(next)) continue;
      found.add(next);
      pending.push(...(visualChildren.get(next) ?? []));
    }
    return found;
  };
  const progressByNodeId = useMemo(() => {
    const result = new Map<string, Progress>();
    displayNodes.forEach((node) => {
      const collection = collectionByRootNode.get(node.id);
      const ids = descendants(node.id);
      const cardIds = collection
        ? new Set(collection.cardIds)
        : new Set(cards.filter((card) => ids.has(card.node_id)).map((card) => card.id));
      const published = [...cardIds].filter((id) => cards.some((card) => card.id === id && card.status === "published")).length;
      const stable = [...cardIds].filter((id) => (snapshot.cardStates[id]?.fsrs.stability ?? 0) > 2).length;
      result.set(node.id, { count: cardIds.size, published, stable, percent: cardIds.size ? Math.round((stable / cardIds.size) * 100) : 0 });
    });
    return result;
  }, [cards, collectionByRootNode, displayNodes, snapshot, visualChildren]);
  const progressFor = (id: string) => progressByNodeId.get(id) ?? { count: 0, published: 0, stable: 0, percent: 0 };
  const mapProgress = progressFor(UNIVERSAL_ROOT_ID);

  const flowNodes: KnowledgeFlowNode[] = useMemo(() => displayNodes.map((node) => {
    const position = layout.positions.get(node.id)!;
    const progress = progressFor(node.id);
    const collection = collectionByRootNode.get(node.id);
    const availableCount = collection
      ? collection.cardIds.filter((id) => cards.some((card) => card.id === id && card.status === "published")).length
      : 0;
    return {
      id: node.id,
      type: "knowledge",
      position: { x: position.x - 112, y: position.y - 70 },
      data: { displayNode: node, progress, collection, availableCount, sessionOnly, onStartCollection, onInspect: setInspectedNodeId },
      draggable: false,
      connectable: false,
      selectable: false,
      ariaLabel: collection && availableCount ? `${node.title}. Bấm để học ${availableCount} thẻ.` : `${node.title}. ${progress.published} thẻ học ngay.`,
    };
  }), [cards, collectionByRootNode, displayNodes, layout.positions, onStartCollection, progressByNodeId, sessionOnly]);
  const flowEdges: KnowledgeFlowEdge[] = useMemo(() => layout.skeletonEdges.map((edge, index) => ({
    id: `${edge.from}-${edge.to}-${edge.type}-${index}`,
    source: edge.from,
    target: edge.to,
    type: "knowledge",
    data: { relation: "growth" },
    ariaLabel: `${labelFor(edge.to)} mọc từ ${labelFor(edge.from)} trên cây ghi nhớ`,
  })), [displayNodes, layout.skeletonEdges]);

  const inspectedNode = inspectedNodeId
    ? displayNodes.find((node) => node.id === inspectedNodeId)
    : null;
  const inspectedRelations = inspectedNodeId
    ? projection.edges.filter((edge) => edge.from === inspectedNodeId || edge.to === inspectedNodeId)
    : [];
  const describeRelation = (edge: ConceptEdge) => {
    const outgoing = edge.from === inspectedNodeId;
    const other = labelFor(outgoing ? edge.to : edge.from);
    if (edge.type === "prerequisite") return outgoing ? `Mở đường tới: ${other}` : `Nền nên học trước: ${other}`;
    if (edge.type === "part_of") return outgoing ? `Tỏa ra nhánh: ${other}` : `Mọc từ nhánh: ${other}`;
    if (edge.type === "contrasts_with") return `Đối chiếu với: ${other}`;
    if (edge.type === "applies_to") return outgoing ? `Áp dụng vào: ${other}` : `Nhận áp dụng từ: ${other}`;
    return outgoing ? `Có ví dụ: ${other}` : `Là ví dụ của: ${other}`;
  };

  return <section className="map-page map-home" data-testid="map-home">
    <div className="map-home-stage">
      <div className="knowledge-flow" data-testid="knowledge-tree">
        <div className="knowledge-flow-canvas" data-testid="tree-map">
          <ReactFlow nodes={flowNodes} edges={flowEdges} nodeTypes={nodeTypes} edgeTypes={edgeTypes} fitView fitViewOptions={{ padding: phoneInitialView ? 0.08 : 0.18, minZoom: phoneInitialView ? 0.44 : 0.08, maxZoom: 1.08 }} minZoom={0.08} maxZoom={2.2} nodesDraggable={false} nodesConnectable={false} elementsSelectable={false} deleteKeyCode={null} panOnDrag zoomOnPinch zoomOnScroll zoomOnDoubleClick ariaLabelConfig={{ "node.a11yDescription.default": "Nhánh có dòng Bấm để học sẽ mở ngay bộ thẻ tương ứng." }}>
            <Background color="#d9d0c3" gap={28} size={1} />
            <MiniMap pannable zoomable nodeColor={(node) => node.id === UNIVERSAL_ROOT_ID ? "#ef6d4d" : "#94b8b7"} maskColor="rgba(247, 242, 233, .72)" />
            <Controls showInteractive={false} />
          </ReactFlow>
        </div>
        <div className="map-canvas-summary" aria-label={sessionOnly ? `Toàn cây có ${mapProgress.published} thẻ học ngay và ${mapProgress.count - mapProgress.published} thẻ chờ duyệt` : `Toàn cây có ${mapProgress.stable} trên ${mapProgress.count} thẻ đã bền`}>
          <strong>{sessionOnly ? mapProgress.published : `${mapProgress.stable}/${mapProgress.count}`}</strong>
          <span>{sessionOnly ? `${mapProgress.count - mapProgress.published} chờ duyệt` : "thẻ đã bền"}</span>
        </div>
        <div className="tree-legend" aria-label="Hướng dẫn bản đồ"><span>Đi từ gốc ở dưới lên thân, cành và lá · bấm nhánh có thẻ để học</span></div>
        {inspectedNode && <aside className="map-node-relations surface" aria-label={`Liên kết học thêm của ${inspectedNode.title}`}>
          <div><span className="eyebrow">LIÊN KẾT HỌC THÊM</span><button type="button" className="text-button" onClick={() => setInspectedNodeId(null)} aria-label="Đóng liên kết học thêm">Đóng</button></div>
          <h2>{inspectedNode.title}</h2>
          <p>{inspectedNode.purpose}</p>
          {inspectedRelations.length ? <ul>{inspectedRelations.map((edge, index) => <li key={`${edge.from}-${edge.to}-${edge.type}-${index}`}>{describeRelation(edge)}</li>)}</ul> : <p>Nhánh này chưa có liên kết phụ.</p>}
        </aside>}
      </div>
    </div>
    <table className="map-accessible-table sr-only"><caption>Bản đồ tri thức, liên kết và các bộ thẻ có thể học</caption><thead><tr><th>Nút</th><th>Loại</th><th>Liên kết</th><th>Tiến độ</th><th>Học</th></tr></thead><tbody>{displayNodes.map((node) => { const progress = progressFor(node.id); const collection = collectionByRootNode.get(node.id); const availableCount = collection?.cardIds.filter((id) => cards.some((card) => card.id === id && card.status === "published")).length ?? 0; const relations = projection.edges.filter((edge) => edge.from === node.id || edge.to === node.id).map((edge) => { const other = edge.from === node.id ? labelFor(edge.to) : labelFor(edge.from); return `${edge.type}: ${other}`; }).join("; "); return <tr key={node.id}><th scope="row">{node.title}</th><td>{treeKindLabels[node.kind]}</td><td>{relations || "Chưa có"}</td><td>{sessionOnly ? `${progress.published} thẻ học ngay` : `${progress.stable}/${progress.count} thẻ đã bền`}</td><td>{collection && availableCount ? <button type="button" onClick={() => onStartCollection(collection)}>Học {collection.title}</button> : "Chưa có bộ thẻ đã duyệt"}</td></tr>; })}</tbody></table>
  </section>;
}
