import { useEffect, useMemo, useRef, useState } from "react";
import { APPROVED_ENGLISH_COLLECTIONS } from "./approvedCurriculum";
import { exportCardPacket, importPacketAsDraft } from "./contentPacket";
import {
  EMPOWER_KNOWLEDGE_COLLECTIONS,
  EMPOWER_VOCABULARY_COLLECTION,
} from "./empowerCurriculum";
import { COLLECTION_FIXTURES } from "./collections";
import { COMMON_SPOKEN_VOCABULARY_COLLECTION } from "./commonSpokenVocabulary";
import { GraphBranchAuthoring } from "./GraphBranchAuthoring";
import { archiveCard, publishCardDraft, saveCardDraft } from "./localWorkspace";
import {
  PENDING_VOCABULARY_REVIEW_COUNT,
  PENDING_VOCABULARY_REVIEW_ITEMS,
} from "./vocabularyReview";
import type { CardCollection } from "./featureTypes";
import type {
  Card,
  CardStatus,
  CardType,
  ConceptEdge,
  ConceptNode,
  LearnerId,
} from "./types";

interface CardLibraryViewProps {
  cards: Card[];
  nodes: ConceptNode[];
  edges: ConceptEdge[];
  learnerId: LearnerId;
  onChanged: () => void;
}

const PAGE_SIZE = 18;
const ALL_COLLECTIONS: readonly CardCollection[] = COLLECTION_FIXTURES;

const statusLabels: Record<CardStatus, string> = {
  draft: "Bản nháp",
  review: "Chờ duyệt",
  published: "Đang học",
  archived: "Đã lưu trữ",
};

const typeLabels: Record<CardType, string> = {
  core_recall: "Gọi lại cốt lõi",
  mechanism: "Cơ chế",
  contrast: "Đối chiếu",
  boundary: "Ranh giới",
  application: "Áp dụng",
  production: "Tự tạo",
};

function sourceLabel(card: Card): string {
  if (card.id.startsWith("coursebook-a2-")) return "Empower A2";
  if (card.id.startsWith("core-en-")) return "English Core";
  if (card.id.startsWith("spoken-vocab-")) return "Từ vựng khẩu ngữ";
  if (card.id.startsWith("web-")) return "Web Systems";
  if (card.id.startsWith("ai-core-")) return "AI Agent Core";
  return "Tự tạo";
}

export function CardLibraryView({
  cards,
  nodes,
  edges,
  learnerId,
  onChanged,
}: CardLibraryViewProps) {
  const [editing, setEditing] = useState<Card | null>(null);
  const [packetText, setPacketText] = useState("");
  const [notice, setNotice] = useState<string | null>(null);
  const [query, setQuery] = useState("");
  const [collectionFilter, setCollectionFilter] = useState("all");
  const [statusFilter, setStatusFilter] = useState<"all" | CardStatus>("all");
  const [page, setPage] = useState(1);
  const [confirmArchive, setConfirmArchive] = useState(false);
  const editButtons = useRef(new Map<string, HTMLButtonElement>());

  const nodeById = useMemo(
    () => new Map(nodes.map((node) => [node.id, node])),
    [nodes],
  );
  const collectionByCardId = useMemo(() => {
    const result = new Map<string, CardCollection>();
    ALL_COLLECTIONS.forEach((collection) =>
      collection.cardIds.forEach((cardId) => {
        if (!result.has(cardId)) result.set(cardId, collection);
      }),
    );
    return result;
  }, []);

  const filteredCards = useMemo(() => {
    const needle = query.trim().toLocaleLowerCase("vi");
    return [...cards]
      .filter((card) => {
        const collection = collectionByCardId.get(card.id);
        if (
          collectionFilter !== "all" &&
          (collectionFilter === "local"
            ? Boolean(collection)
            : collection?.id !== collectionFilter)
        ) return false;
        if (statusFilter !== "all" && card.status !== statusFilter) return false;
        if (!needle) return true;
        const haystack = [
          card.id,
          card.prompt,
          card.model_answer,
          card.explanation,
          card.transfer_prompt,
          card.transfer_answer ?? "",
          card.glossary_refs?.join(" ") ?? "",
          card.source_refs.join(" "),
          nodeById.get(card.node_id)?.title ?? card.node_id,
          collection?.title ?? "",
          sourceLabel(card),
          statusLabels[card.status],
        ].join(" ").toLocaleLowerCase("vi");
        return haystack.includes(needle);
      })
      .sort((a, b) => {
        const collectionA = collectionByCardId.get(a.id)?.title ?? "zz";
        const collectionB = collectionByCardId.get(b.id)?.title ?? "zz";
        return collectionA.localeCompare(collectionB, "vi") || a.id.localeCompare(b.id);
      });
  }, [cards, collectionByCardId, collectionFilter, nodeById, query, statusFilter]);

  const filteredReviewItems = useMemo(() => {
    if (statusFilter !== "review" || collectionFilter !== "all") return [];
    const needle = query.trim().toLocaleLowerCase("vi");
    return PENDING_VOCABULARY_REVIEW_ITEMS.filter((item) => {
      if (!needle) return true;
      return [
        item.id,
        item.headword_or_phrase,
        item.part_of_speech,
        item.meaning_vi,
        item.original_example,
        item.high_value_pattern,
        item.common_confusion ?? "",
        item.proposed_node_id,
        item.observed_need,
      ].join(" ").toLocaleLowerCase("vi").includes(needle);
    });
  }, [collectionFilter, query, statusFilter]);

  const resultCount = filteredCards.length + filteredReviewItems.length;
  const pageCount = Math.max(1, Math.ceil(resultCount / PAGE_SIZE));
  const pageStart = (page - 1) * PAGE_SIZE;
  const pageEnd = page * PAGE_SIZE;
  const visibleCards = filteredCards.slice(pageStart, pageEnd);
  const visibleReviewItems = filteredReviewItems.slice(
    Math.max(0, pageStart - filteredCards.length),
    Math.max(0, pageEnd - filteredCards.length),
  );

  useEffect(() => setPage(1), [query, collectionFilter, statusFilter]);
  useEffect(() => {
    if (page > pageCount) setPage(pageCount);
  }, [page, pageCount]);

  const blank = (): Card => ({
    id: `local-card-${Date.now()}`,
    node_id: nodes[0]?.id ?? "core-en-module-01",
    card_type: "core_recall",
    prompt: "",
    model_answer: "",
    explanation: "",
    misconception: "",
    transfer_prompt: "",
    transfer_answer: "",
    prerequisite_node_ids: [],
    source_refs: ["local-authoring:p0"],
    status: "draft",
    author: learnerId,
    reviewer: null,
  });

  const update = (key: keyof Card, value: string) =>
    setEditing((card) => (card ? { ...card, [key]: value } : card));
  const updateGlossaryRefs = (value: string) =>
    setEditing((card) => card ? {
      ...card,
      glossary_refs: value.split(",").map((part) => part.trim()).filter(Boolean),
    } : card);

  const validEditing = () => {
    if (!editing?.prompt.trim() || !editing.model_answer.trim()) {
      setNotice("Câu hỏi và đáp án ngắn là bắt buộc.");
      return false;
    }
    return true;
  };

  const closeEditor = () => {
    const cardId = editing?.id;
    setEditing(null);
    setConfirmArchive(false);
    if (cardId) requestAnimationFrame(() => editButtons.current.get(cardId)?.focus());
  };

  const persist = (publish: boolean) => {
    if (!editing || !validEditing()) return;
    saveCardDraft({
      ...editing,
      author: editing.author || learnerId,
      transfer_answer: editing.transfer_answer?.trim() || undefined,
      glossary_refs: [...new Set(editing.glossary_refs ?? [])],
    });
    if (publish) publishCardDraft(editing.id);
    setNotice(publish ? "Đã lưu và đưa thẻ vào cây học." : "Đã lưu bản nháp; lịch sử học cũ vẫn được giữ.");
    closeEditor();
    onChanged();
  };

  const archiveEditing = () => {
    if (!editing) return;
    saveCardDraft(editing);
    archiveCard(editing.id);
    setNotice("Đã lưu trữ thẻ; lịch sử học vẫn còn.");
    closeEditor();
    onChanged();
  };

  const importCards = () => {
    try {
      const imported = importPacketAsDraft(JSON.parse(packetText));
      imported.forEach((card) => saveCardDraft(card));
      setPacketText("");
      setNotice(`Đã nhập ${imported.length} thẻ ở trạng thái bản nháp.`);
      onChanged();
    } catch (error) {
      setNotice(error instanceof Error ? error.message : "Packet không hợp lệ");
    }
  };

  const exportVisible = () => {
    const packet = exportCardPacket({
      packet_id: `export-${Date.now()}`,
      created_at: new Date().toISOString(),
      created_by: { actor_type: "human", actor_id: learnerId },
      sources: [{
        source_ref: "local-export",
        kind: "workspace",
        raw_private_content_included: false,
      }],
    }, cards);
    setPacketText(JSON.stringify(packet, null, 2));
    setNotice("Đã tạo packet để bạn sao chép cho AI khác.");
  };

  const openEditor = (card: Card) => {
    setConfirmArchive(false);
    setEditing({ ...card });
  };

  return (
    <section className="library-page">
      <div className="page-heading library-heading">
        <div>
          <span className="eyebrow">THƯ VIỆN THẺ</span>
          <h1>Gọn để tìm,<br /><em>mở khi cần sửa.</em></h1>
          <p className="map-subtitle">
            {cards.length} thẻ trong một danh mục. Đáp án và phần giải thích chỉ mở sau khi bạn bấm Sửa.
          </p>
        </div>
        <button className="button button-dark" onClick={() => openEditor(blank())}>+ Thẻ mới</button>
      </div>

      <section className="library-catalog surface" aria-labelledby="card-catalog-title">
        <div className="library-filter-grid">
          <label className="library-search">
            <span id="card-catalog-title">Tìm thẻ</span>
            <input
              type="search"
              value={query}
              onChange={(event) => setQuery(event.target.value)}
              placeholder="Câu hỏi, thuật ngữ, nhánh hoặc nguồn…"
            />
          </label>
          <label>
            <span>Bộ thẻ</span>
            <select value={collectionFilter} onChange={(event) => setCollectionFilter(event.target.value)}>
              <option value="all">Tất cả các bộ</option>
              <option value="local">Thẻ tự tạo / chưa xếp bộ</option>
              <optgroup label="Từ vựng khẩu ngữ">
                <option value={COMMON_SPOKEN_VOCABULARY_COLLECTION.id}>{COMMON_SPOKEN_VOCABULARY_COLLECTION.title}</option>
              </optgroup>
              <optgroup label="English Core">
                {APPROVED_ENGLISH_COLLECTIONS.map((collection) => <option key={collection.id} value={collection.id}>{collection.title}</option>)}
              </optgroup>
              <optgroup label="Empower A2">
                {[...EMPOWER_KNOWLEDGE_COLLECTIONS, EMPOWER_VOCABULARY_COLLECTION].map((collection) => <option key={collection.id} value={collection.id}>{collection.title}</option>)}
              </optgroup>
              <optgroup label="Các bộ khác">
                {COLLECTION_FIXTURES.filter((c) =>
                  !APPROVED_ENGLISH_COLLECTIONS.some((a) => a.id === c.id) &&
                  ![...EMPOWER_KNOWLEDGE_COLLECTIONS, EMPOWER_VOCABULARY_COLLECTION].some((e) => e.id === c.id) &&
                  c.id !== COMMON_SPOKEN_VOCABULARY_COLLECTION.id
                ).map((collection) => <option key={collection.id} value={collection.id}>{collection.title}</option>)}
              </optgroup>
            </select>
          </label>
          <label>
            <span>Trạng thái</span>
            <select value={statusFilter} onChange={(event) => setStatusFilter(event.target.value as "all" | CardStatus)}>
              <option value="all">Tất cả</option>
              <option value="published">Đang học</option>
              <option value="draft">Bản nháp</option>
              <option value="review">Chờ duyệt</option>
              <option value="archived">Đã lưu trữ</option>
            </select>
          </label>
        </div>

        <div className="library-results-bar" aria-live="polite">
          <strong>{resultCount}</strong> kết quả
          <span>· trang {page}/{pageCount}</span>
        </div>

        <div className="compact-card-list" data-testid="compact-card-list">
          {visibleCards.map((card, index) => {
            const collection = collectionByCardId.get(card.id);
            return <article className={`compact-card-row ${card.status}`} key={card.id} data-testid={`library-row-${card.id}`}>
              <span className="compact-card-number">{String((page - 1) * PAGE_SIZE + index + 1).padStart(3, "0")}</span>
              <div className="compact-card-copy">
                <h2>{card.prompt}</h2>
                <p>{typeLabels[card.card_type]} · {nodeById.get(card.node_id)?.title ?? card.node_id} · {sourceLabel(card)}</p>
              </div>
              <span className={`card-status-label ${card.status}`}>{statusLabels[card.status]}</span>
              <button
                ref={(element) => {
                  if (element) editButtons.current.set(card.id, element);
                  else editButtons.current.delete(card.id);
                }}
                type="button"
                className="text-button compact-edit-button"
                onClick={() => openEditor(card)}
                aria-label={`Sửa thẻ: ${card.prompt}`}
              >Sửa</button>
              <span className="sr-only">{collection?.title ?? "Chưa xếp bộ"}</span>
            </article>;
          })}
          {visibleReviewItems.map((item, index) => {
            const number = filteredCards.length + Math.max(0, pageStart - filteredCards.length) + index + 1;
            return <article
              className="compact-card-row review vocabulary-review-row"
              key={item.id}
              data-testid={`vocabulary-review-row-${item.id}`}
            >
              <span className="compact-card-number">{String(number).padStart(3, "0")}</span>
              <div className="compact-card-copy">
                <h2>{item.headword_or_phrase}</h2>
                <p>Từ/cụm từ mới · {item.meaning_vi} · {item.proposed_node_id}</p>
              </div>
              <span className="card-status-label review">Chờ Hiệp duyệt</span>
              <span className="compact-review-note">Chưa đưa vào học</span>
              <span className="sr-only">{item.high_value_pattern}. {item.observed_need}</span>
            </article>;
          })}
          {!visibleCards.length && !visibleReviewItems.length && <p className="library-empty">Không tìm thấy thẻ phù hợp. Hãy thử từ khóa hoặc bộ thẻ khác.</p>}
        </div>

        {pageCount > 1 && <nav className="library-pagination" aria-label="Phân trang thẻ">
          <button type="button" disabled={page === 1} onClick={() => setPage((value) => Math.max(1, value - 1))}>← Trước</button>
          <span>{pageStart + 1}–{Math.min(pageEnd, resultCount)} / {resultCount}</span>
          <button type="button" disabled={page === pageCount} onClick={() => setPage((value) => Math.min(pageCount, value + 1))}>Sau →</button>
        </nav>}
      </section>

      <details className="library-tools surface">
        <summary><span><span className="eyebrow">CÔNG CỤ QUẢN LÝ</span>Thêm nhánh · nhập/xuất cho AI</span><span data-testid="vocabulary-review-summary">{PENDING_VOCABULARY_REVIEW_COUNT} từ mới thực sự chờ duyệt</span></summary>
        <p className="library-tools-note">
          Chỉ mục từ/cụm từ mới thực sự mới cần Hiệp duyệt trước. Thẻ kiến thức được chỉnh trực tiếp khi gặp vấn đề trong lúc học.
        </p>
        <GraphBranchAuthoring nodes={nodes} edges={edges} learnerId={learnerId} onChanged={onChanged} />
        <section className="packet-panel">
          <div>
            <span className="eyebrow">AI HANDOFF · JSON</span>
            <h2>Packet cho phiên AI khác</h2>
            <p>Không chứa tiến độ riêng của Hiệp hoặc Hoàng.</p>
            <div className="library-tool-actions">
              <button className="text-button" onClick={exportVisible}>Xuất tất cả thẻ</button>
              <button className="text-button" onClick={() => setPacketText("")}>Xóa vùng packet</button>
            </div>
          </div>
          <textarea value={packetText} onChange={(event) => setPacketText(event.target.value)} placeholder="Dán card-packet.v1 để nhập bản nháp, hoặc bấm Xuất tất cả thẻ." rows={8} />
          <button className="button button-primary" onClick={importCards}>Kiểm tra và nhập bản nháp</button>
        </section>
      </details>

      {editing && <div className="library-editor-backdrop" role="presentation" onMouseDown={(event) => { if (event.target === event.currentTarget) closeEditor(); }}>
        <section
          className="editor-card surface"
          role="dialog"
          aria-modal="true"
          aria-labelledby="card-editor-title"
          onKeyDown={(event) => { if (event.key === "Escape") closeEditor(); }}
        >
          <div className="editor-head">
            <div><span className="eyebrow">CHỈNH SỬA THẺ</span><h2 id="card-editor-title">{editing.id}</h2></div>
            <button className="text-button" onClick={closeEditor}>Đóng</button>
          </div>
          <div className="editor-scroll">
            <div className="editor-grid">
              <label>Nhánh<select value={editing.node_id} onChange={(event) => update("node_id", event.target.value)}>{nodes.map((node) => <option key={node.id} value={node.id}>{node.title}</option>)}</select></label>
              <label>Loại thẻ<select value={editing.card_type} onChange={(event) => update("card_type", event.target.value)}>{Object.entries(typeLabels).map(([value, label]) => <option key={value} value={value}>{label}</option>)}</select></label>
            </div>
            <label>Câu hỏi<textarea autoFocus value={editing.prompt} onChange={(event) => update("prompt", event.target.value)} rows={3} placeholder="Buộc người học tự gọi đáp án" /></label>
            <label>Đáp án ngắn<textarea value={editing.model_answer} onChange={(event) => update("model_answer", event.target.value)} rows={2} placeholder="Một hạt nhớ rõ, ngắn và đủ ý" /></label>
            <label>Vì sao<textarea value={editing.explanation} onChange={(event) => update("explanation", event.target.value)} rows={3} /></label>
            <label>Thử chuyển sang tình huống mới<textarea value={editing.transfer_prompt} onChange={(event) => update("transfer_prompt", event.target.value)} rows={2} /></label>
            <label>Một cách làm mẫu<textarea value={editing.transfer_answer ?? ""} onChange={(event) => update("transfer_answer", event.target.value)} rows={2} /></label>
            <label>Thuật ngữ có thể bấm để hiểu<input value={(editing.glossary_refs ?? []).join(", ")} onChange={(event) => updateGlossaryRefs(event.target.value)} placeholder="finite-verb, clause, subject" /></label>
          </div>
          <div className="editor-actions">
            <button className="button" onClick={() => persist(false)}>Lưu bản nháp</button>
            <button className="button button-primary" onClick={() => persist(true)}>Lưu và đưa vào học</button>
            {!confirmArchive
              ? <button className="text-button danger" onClick={() => setConfirmArchive(true)}>Lưu trữ thẻ</button>
              : <span className="archive-confirm">Chắc chắn? <button className="text-button danger" onClick={archiveEditing}>Xác nhận</button> <button className="text-button" onClick={() => setConfirmArchive(false)}>Không</button></span>}
          </div>
        </section>
      </div>}

      {notice && <p className="toast" role="status">{notice}</p>}
    </section>
  );
}
