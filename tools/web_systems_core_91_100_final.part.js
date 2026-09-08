// 91–100 · Full-stack integration
add("fullstack", "web-integration-flow", "application", "Theo dấu thao tác Create task và nêu representation ở mỗi boundary.", "Form state → JS object → JSON request → validated server data → BSON document → JSON response → React state → DOM.", "Cùng một ý định được mã hóa nhiều lần; parse/validate/map ở từng boundary phải có chủ đích.", "Một object duy nhất đi nguyên vẹn từ input đến database rồi quay lại.", "Theo dấu thao tác Edit title qua cùng các tầng.", "Input state → PATCH JSON → params id + validated body → $set document → updated JSON → replace item by id in state → render.", ["web-representation", "web-boundary", "web-json", "web-bson", "web-render"]);
add("fullstack", "web-integration-flow", "production", "Thiết kế contract tối thiểu cho CRUD /tasks bằng method, path và status chính.", "GET /tasks→200; POST /tasks→201; PATCH /tasks/:id→200/204; DELETE /tasks/:id→204; input sai→4xx; lỗi server→500.", "Method/path thể hiện intent và identity; status cho client phân nhánh outcome.", "Mọi thao tác CRUD nên dùng POST và trả 200.", "Thêm endpoint lấy một task và not-found behavior.", "GET /tasks/:id → 200 kèm task; id sai định dạng →400; id hợp lệ không tồn tại/không thấy trong scope→404.", ["web-contract", "web-endpoint", "web-status-code", "web-route"]);
add("fullstack", "web-integration-flow", "boundary", "Validation nên chia giữa client, server và database thế nào?", "Client cho feedback sớm; server là authority kiểm tra type/quyền/business rules; database giữ invariant cuối như unique/schema khi phù hợp.", "Cùng rule có thể hiện ở nhiều tầng vì mục tiêu khác nhau, nhưng server không được tin client.", "Chỉ validate ở database là UX tốt; chỉ validate ở React là an toàn.", "Username phải unique. Ba tầng làm gì?", "Client báo sớm; server normalize/validate và xử lý conflict; database unique index bảo vệ race condition.", ["web-feedback", "web-boundary", "web-contract", "web-index"]);
add("fullstack", "web-integration-flow", "contrast", "Search/filter nào nên derived trong React, khi nào phải đẩy vào API/MongoDB?", "Dataset nhỏ đã tải: derive ở render; dataset lớn/phân trang: query server và index database, trả page có contract rõ.", "Không nhân đôi filtered state; nơi thực thi phụ thuộc data ownership và cost.", "Mọi filter đều cần Effect và endpoint riêng.", "10.000 tasks, cần search và sort. Thiết kế dòng dữ liệu.", "React giữ query/sort controls; gửi query params; Express validate; Mongo filter/sort/index; response trả page; UI render loading/empty/error.", ["web-derived-state", "web-access-pattern", "web-index", "web-contract"]);
add("fullstack", "web-integration-flow", "mechanism", "Một stable task id nối React key, URL param và MongoDB _id thế nào mà không đồng nhất kiểu?", "Chúng cùng biểu diễn entity identity qua các boundary; React dùng key, URL dùng string, server validate/convert sang ObjectId.", "Giữ ý nghĩa identity nhất quán nhưng chuyển representation/type đúng ở boundary.", "Có cùng chữ id nghĩa mọi tầng dùng cùng type object.", "Reorder list rồi PATCH task. Điều gì ngăn sửa nhầm item?", "Dùng stable task id làm key và request path; server convert/authorize id; không dùng array index làm identity.", ["web-identity", "web-key", "web-objectid", "web-boundary"]);
add("fullstack", "web-integration-debug", "application", "Vì sao nên mô hình UI bằng loading/empty/ready/saving/error thay vì nhiều booleans?", "Một status hữu hạn loại trạng thái mâu thuẫn và khiến mỗi response/event có transition quan sát được.", "Error không chỉ console.log; UI cần feedback và khả năng retry có chủ đích.", "isLoading, isSuccess và isError cùng true vẫn không sao.", "Request lưu thất bại sau optimistic update. UI cần state/transition nào?", "Chuyển saving→error, giữ/rollback dữ liệu theo policy, hiển thị lỗi và cho retry; không giả success.", ["web-state", "web-feedback", "web-response"]);
add("fullstack", "web-integration-flow", "contrast", "CORS, authentication, authorization và secret storage bảo vệ bốn thứ khác nhau nào?", "CORS là browser read policy; authentication xác định ai; authorization kiểm tra quyền; secret chỉ tồn tại ở trusted server environment.", "Không cơ chế nào thay cơ chế kia; bảo mật cần boundary server và query scoped theo identity.", "API không hiện nút xóa và bật CORS chặt là đủ.", "Kẻ dùng curl gọi DELETE dù UI ẩn nút. Điều gì chặn?", "Server authentication + authorization và scoped database operation; CORS/hidden UI không chặn curl.", ["web-cors", "web-authorization", "web-env", "web-boundary"]);
add("fullstack", "web-integration-flow", "boundary", "Khi Bootstrap và custom CSS cùng style React component, nên phân quyền thế nào?", "React sở hữu state/markup; Bootstrap cung cấp grid/utilities; custom CSS sở hữu rule riêng qua class/layer/token có chủ đích.", "Tránh để Bootstrap JS và React cùng sửa cùng open state, hoặc override utility bằng cuộc chiến specificity.", "Cứ thêm !important vào file CSS cuối là boundary rõ.", "Dựng modal React responsive dùng Bootstrap. Ai sở hữu open/close?", "React state sở hữu open/close; Bootstrap CSS/layout tạo presentation. Chỉ dùng plugin nếu lifecycle/cleanup và ownership được tích hợp rõ.", ["web-component", "web-state", "web-utility-class", "web-cascade"]);
add("fullstack", "web-integration-debug", "application", "Request chậm: hãy nêu chuỗi bằng chứng để đặt lỗi đúng tầng.", "Đo render/UI → Network timing → Express middleware/handler → event-loop blocking → Mongo query explain/index; tối ưu tầng có bằng chứng.", "Không đo sẽ dễ memo React khi bottleneck là collection scan, hoặc thêm index khi CPU callback đang chặn.", "Ứng dụng chậm thì luôn do React render quá nhiều.", "Network chờ 2s, server log handler 1.9s, Mongo explain quét toàn collection. Ưu tiên gì?", "Sửa query/access pattern và index phù hợp, rồi đo lại; chưa có bằng chứng cần memo UI.", ["web-feedback", "web-blocking", "web-index", "web-access-pattern"]);
add("fullstack", "web-integration-debug", "production", "Trong 60 phút, một mini-app quản lý đội thi cần acceptance criteria nào để chứng minh hiểu full-stack?", "CRUD chạy thật; validation server; stable ids; responsive UI; loading/empty/error; Mongo persistence; một query/index; lỗi không lộ secret.", "Tiêu chí quan sát được tốt hơn checklist thư viện. Làm vertical slice Create/List trước rồi mở Update/Delete/search.", "Import đủ React, Bootstrap, Express và MongoDB là hoàn thành.", "Nếu chỉ còn 20 phút và Create/List đã chạy, ưu tiên gì?", "Hoàn thiện validation/error states và một Update/Delete end-to-end trước trang trí; giữ contract chạy được và kiểm thử luồng chính.", ["web-contract", "web-boundary", "web-feedback", "web-responsive", "web-index"]);

const descriptions = {
  "web-platform": "Tám thẻ phân vai hệ thống và giữ contract qua HTTP/JSON/trust boundaries.",
  javascript: "Mười tám thẻ từ value và function đến identity, Promise, event loop và fetch.",
  css: "Mười hai thẻ suy bố cục từ cascade, box, flow, axes và responsive constraints.",
  bootstrap: "Sáu thẻ dùng Bootstrap 5.3 như abstraction có boundary, không như phép màu.",
  react: "Mười tám thẻ dựng mental model state-to-UI, purity, ownership, identity và Effects.",
  node: "Sáu thẻ tách JavaScript khỏi runtime và hiểu I/O, blocking, streams cùng secrets.",
  express: "Tám thẻ lần request qua middleware, route, validation, status và error/security path.",
  mongodb: "Mười thẻ thiết kế document, query, index và atomic boundary theo access patterns.",
  fullstack: "Mười thẻ ghép một vertical slice và chẩn đoán bằng evidence qua mọi tầng.",
};

const collections = specs.map((spec) => ({
  id: `collection-web-${spec.id}`,
  track: "web-systems",
  node_id: spec.node,
  title: spec.title,
  description: descriptions[spec.id],
  card_ids: cards.filter((card) => card.deck === spec.id).map((card) => card.id),
  status: "review",
}));

const requiredFields = ["id", "node_id", "card_type", "prompt", "model_answer", "explanation", "misconception", "transfer_prompt", "transfer_answer", "glossary_refs", "prerequisite_node_ids", "source_refs", "status", "author", "reviewer"];
const nodeIds = new Set(nodes.map((node) => node.id));
if (cards.length !== 100 || new Set(cards.map((card) => card.id)).size !== 100) throw new Error(`Expected 100 unique cards, got ${cards.length}`);
for (const spec of specs) {
  const actual = cards.filter((card) => card.deck === spec.id).length;
  if (actual !== spec.count) throw new Error(`${spec.id}: expected ${spec.count}, got ${actual}`);
}
for (const card of cards) {
  for (const field of requiredFields) if (!(field in card)) throw new Error(`${card.id}: missing ${field}`);
  if (!nodeIds.has(card.node_id)) throw new Error(`${card.id}: unknown node ${card.node_id}`);
  if (card.prerequisite_node_ids.includes(card.node_id)) throw new Error(`${card.id}: self prerequisite`);
  if (!card.transfer_prompt.trim() || !card.transfer_answer.trim()) throw new Error(`${card.id}: unpaired transfer`);
}
for (const edge of edges) if (!nodeIds.has(edge.from) || !nodeIds.has(edge.to)) throw new Error(`Unknown edge endpoint ${edge.from} -> ${edge.to}`);

const packet = {
  schema_version: 1,
  packet_id: "web-systems-generative-core-v1",
  curriculum_id: "web-systems-generative-core-v1",
  status: "review",
  created_at: "2026-09-08",
  provenance: {
    source_registry: "content/sources/web-systems-official-sources-v1.json",
    owner_request: "Create principle-first cards for the React, Bootstrap, CSS3, Express.js, Node.js, MongoDB and JavaScript contest stack to study immediately.",
    transformation: "Original Vietnamese open-recall prompts, compact model answers, causal explanations and novel worked transfers synthesized from official documentation.",
    review_boundary: "Non-lexeme knowledge is eligible for runtime publication under Hiệp's standing policy after recorded schema, provenance, fresh-agent and regression gates. No true lexeme records are present."
  },
  nodes,
  edges,
  collections,
  cards,
};
const serialized = `${JSON.stringify(packet, null, 2)}\n`;
const sourceSha256 = createHash("sha256").update(serialized).digest("hex");
const approval = {
  schema_version: 1,
  decision_id: "web-systems-v1-owner-request-and-standing-policy-2026-09-08",
  decided_by: "hiep",
  decided_at: "2026-09-08",
  decision: "approved_for_published_study_by_owner_request_and_non_lexeme_standing_policy",
  curriculum_id: packet.curriculum_id,
  source_sha256: sourceSha256,
  approved_scope: {
    rule: "all 100 source-linked non-lexeme cards in the immutable packet; no true lexeme records",
    expected_count: 100
  },
  card_ids: cards.map((card) => card.id),
  collection_ids: collections.map((collection) => collection.id),
  notes: "AI critique is not Human approval by itself. This manifest applies Hiệp's prior non-lexeme policy plus his explicit 2026-09-08 request to create these cards for immediate study."
};
writeFileSync(packetPath, serialized, "utf8");
writeFileSync(approvalPath, `${JSON.stringify(approval, null, 2)}\n`, "utf8");
console.log(`generated ${cards.length} cards; sha256=${sourceSha256}`);
