# ADR-0024 — Bảng màu giao diện tối Obsidian Parchment

- Status: accepted
- Date: 2026-09-09
- Decision owner: hiep
- Scope: Hệ thống giao diện, bảng màu Dark Mode, CSS custom properties và điều khiển người dùng

## Context

Twogether được thiết kế ban đầu với ngôn ngữ thẩm mỹ báo chí thủ công ấm áp (paper & ink, warm cream `#f3eee5`, deep ink `#25231f`, điểm nhấn san hô `#e86e4d`, khoáng thạch `#6d96a0`, hổ phách `#d4a34e`).
Khi học vào buổi tối hoặc trong môi trường thiếu sáng, nhu cầu về một giao diện tối (Dark Mode) có độ tương phản chuẩn mực, dịu mắt, đồng thời giữ nguyên vẹn cảm xúc thẩm mỹ và tính đồng bộ trên toàn bộ các bề mặt học tập là rất lớn.

## Decision

1. Áp dụng bảng màu **Obsidian Parchment** (giấy đen than ấm):
   - Nền chính (`--paper`): `#161513`
   - Thẻ bề mặt (`--card`): `#211e1a`
   - Chữ chính (`--ink`): `#f0ebe1`
   - Chữ phụ (`--muted`): `#a19a8e`
   - Đường viền (`--line`): `#322e28`
   - San hô (`--coral`): `#f17653`
   - Khoáng thạch (`--blue`): `#7fa8b1`
   - Hổ phách (`--gold`): `#e2b25b`
   - Chấm điểm `Quên` / `Nhớ`: `#3d231b` & `#fca58f` / `#1c332e` & `#8ee3d5`
2. Kích hoạt thông qua thuộc tính `[data-theme="dark"]` trên phần tử `<html>` và hỗ trợ dự phòng qua media query `@media (prefers-color-scheme: dark)`.
3. Lưu trữ sở thích người dùng trong `localStorage` (`twogether.theme`).
4. Đồng bộ màu của `<meta name="theme-color">` theo theme đang hoạt động.
5. Cung cấp nút chuyển đổi nhanh (☀️ Sáng / 🌙 Tối) tại `AppHeader` và màn hình đăng nhập.
6. Đồng bộ toàn diện: Cây tri thức React Flow, Thẻ lật học tập, Thư viện thẻ catalog, Hộp thoại thuật ngữ, Đăng nhập và Thống kê.

## Alternatives considered

- **Invert màu tự động / filter CSS `invert(1)`**: Gây méo mó màu sắc, tương phản kém và mất đi bản sắc ấm áp của dự án.
- **Màu xám công nghiệp phẳng (#121212)**: Lạnh lẽo, không đồng bộ với tinh thần thủ công/botanical của Twogether.
- **Chỉ hỗ trợ system media query mà không có nút toggle**: Không trao quyền chủ động cho học viên chuyển chế độ nhanh trong phiên học.

## Consequences and risks

- Các thành phần cần đảm bảo độ tương phản WCAG AA/AAA cho văn bản và thẻ học tập.
- Không phá vỡ bất kỳ quy ước nào về focus-visible hay prefers-reduced-motion đã được định nghĩa trong smoke gates.

## Focused gate and cumulative gates

- `app.p0-artifact-contract`: `python tools/check_app_artifact.py .`
- `foundation.memory-routing`: `python tools/audit_project_memory.py .`
- Vitest suite: `npm test`
- Production build: `npm run build`

## Rollback

Xóa bỏ các biến `[data-theme="dark"]` và khôi phục `App.tsx` về trạng thái theme tĩnh ban đầu.

## Evidence

- `50-Evidence/dark-theme-editorial-palette-2026-09-09.md`
