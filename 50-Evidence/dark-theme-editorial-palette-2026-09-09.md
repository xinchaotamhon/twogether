# Dark Theme Editorial Palette — 2026-09-09

## Owner direction

Triển khai giao diện tối chuẩn hóa và đồng bộ tuyệt đối với phong cách thiết kế của Twogether ("làm cho tôi 1 giao diện tối, nhưng phải làm chuẩn và đồng bộ với mọi thứ đã có trong folder này").

ADR-0024 ghi nhận quyết định kiến trúc, bảng màu Obsidian Parchment, semantic CSS custom properties, nút chuyển đổi nhanh (☀️/🌙), lưu trữ localStorage và cơ chế đồng bộ toàn diện trên tất cả các bề mặt ứng dụng.

## Changes delivered

1. **Hệ thống Design Tokens Dark Mode**:
   - `:root` cung cấp các biến giao diện sáng và semantic CSS tokens.
   - `[data-theme="dark"]` và `@media (prefers-color-scheme: dark)` cung cấp bảng màu Obsidian Parchment ấm áp (`--paper: #161513`, `--card: #211e1a`, `--ink: #f0ebe1`, `--coral: #f17653`, `--blue: #7fa8b1`, `--gold: #e2b25b`).
2. **Đồng bộ hóa các thành phần giao diện**:
   - Cây tri thức React Flow (Background, MiniMap mask/node, node kind border/gradient, links).
   - Flip card StudyView (card face, attempt textarea, tabs, nút tự chấm `Quên` / `Nhớ`).
   - Thư viện thẻ CardLibraryView (filter grid, compact card rows, pagination, modal soạn thảo thẻ).
   - Thuật ngữ Glossary (inline highlight, dialog modal, chips).
   - Màn hình Đăng nhập & Tiến độ học tập.
3. **Cơ chế điều khiển**:
   - Nút chuyển theme trên `AppHeader` và màn hình `Login`.
   - Lưu trữ `twogether.theme` vào `localStorage`.
   - Cập nhật tự động `<meta name="theme-color">` cho browser shell mobile.

## Verification

- Vitest unit suite: 19 test files, 53 tests passed (100% pass, bao gồm bộ test kiểm chứng `src/theme.test.tsx`).
- `python tools/check_app_artifact.py .`: pass trên source lẫn production `dist/`.
- `python tools/audit_project_memory.py .`: pass, đã quét 81 tệp Markdown không vi phạm policy.
- Production build `npm run build`: `tsc -b && vite build` hoàn thành không có lỗi TypeScript hay cú pháp.
- Anti-flash script trong `index.html` kích hoạt theme ngay trước render, loại bỏ hoàn toàn hiện tượng nhấp nháy sáng trên thiết bị di động / desktop.
