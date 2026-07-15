# Analytics Hub — Module Breakdown & Priority

> **Mục đích:** liệt kê đầy đủ các module của Analytics Hub kèm mức ưu tiên, để hand-off cho Claude viết/dựng lại.
> **Nguồn:** suy ra từ prototype hiện tại (`analytics-home-v2.html`, single source, serve tại `localhost:4000` `/` và `/_v2/`) + kiến trúc GDS 5-layer + Feature Map 5 user-need.
> **Ngày:** 2026-07-08

---

## 1. Bối cảnh & phạm vi

**Analytics Hub** = tầng "mặt tiền" của GDS Data Platform. Theo kiến trúc chuẩn GDS (5 layer), Hub ≈ **2 layer trên cùng (Insights & Creation + Intelligence)** + **Access Management** (cross-cutting Governance & Metadata).

Mọi module map vào **5 user-need** của Feature Map:
| Need | Ý nghĩa |
|---|---|
| **Navigate** | Vào đúng chỗ, chuyển ngữ cảnh, tìm nhanh |
| **Discover** | Tìm ra dashboard / metric / dataset đang có |
| **Understand** | Xem & đọc hiểu dashboard/dữ liệu |
| **Create** | Tự tạo dashboard / live artifact |
| **Collaborate** | Chia sẻ, pin, phân quyền, làm việc nhóm |

Cross-cutting: **Governance & Access** (phân quyền, workspace, chất lượng dữ liệu).

---

## 2. Quy ước ưu tiên (Priority)

| Ký hiệu | Nghĩa |
|---|---|
| **P0** | Core / MVP — Hub không dùng được nếu thiếu; làm trước tiên |
| **P1** | Quan trọng — giá trị cao, dựng sau P0 |
| **P2** | Enhancement — nâng cao / để sau |

**Status trong prototype:** ✅ đã dựng · 🟡 có 1 phần / còn mock · ⬜ chưa có

---

## 3. Breakdown theo nhóm năng lực

### 3.0 — Platform shell & foundation · *Navigate*

| Module | Mô tả | Sub-features chính | Priority | Status |
|---|---|---|---|---|
| App shell & sidebar nav | Khung app: sidebar (Analytics / Quick access / Settings), topbar | Collapse sidebar, active state, nhóm nav | **P0** | ✅ |
| Auth / SSO login | Đăng nhập VNG SSO, gate toàn app | Login screen, session, sign out | **P0** | ✅ |
| Account & user context | Hồ sơ user (role + department), **switch user**, ngữ cảnh phân quyền | Account popup, Switch user, Reset demo access | **P0** | ✅ |
| Global search | Tìm dashboard/metric/dataset/game từ topbar | Search-as-you-type, gợi ý, filter kết quả | **P0** | 🟡 |
| Ask AI assistant | Panel AI hỏi-đáp về dữ liệu, tạo chart từ câu hỏi | Chat session, greeting theo game, build chart | **P1** | 🟡 |
| Notifications | Thông báo (share, cập nhật, request) | Badge, dropdown, mark read | **P1** | 🟡 |

### 3.1 — Home & personalization · *Discover*

| Module | Mô tả | Sub-features chính | Priority | Status |
|---|---|---|---|---|
| Analytics Home (role-adaptive) | Landing thay đổi theo role/scope của user | Chọn archetype (studio vs portfolio) theo role | **P0** | ✅ |
| Key metrics hero (KPI) | KPI card + AI summary + chart cho user theo game | Date range, game selector, KPI conditional format | **P0** | ✅ |
| Portfolio hero | Thay KPI bằng Portfolio metrics + Games leaderboard (FP&A / Studio head) | Stats, bars by studio, leaderboard + thumbnail | **P1** | ✅ |
| Your interest | Recent views + Favourite dashboards/apps | Tabs, edit/pin | **P1** | ✅ |
| Your games | Game user có quyền | Grid, request access, filter theo scope | **P1** | ✅ |
| Explore by data type | Ô nhảy nhanh: Dashboards / Metrics / Datasets / Games / Wiki / Apps | Đếm số, deep-link | **P1** | ✅ |
| Home right rail | GDS Workspace (popular) + Quick actions + Tip | Browse all, create shortcuts | **P1** | ✅ |
| **Empty-state onboarding** | Home cho user chưa có quyền/chưa xem gì | Welcome, Getting started, Request games, discovery | **P1** | ✅ |
| Customize / Layout picker | Bật/tắt section + đổi layout hero (Studio↔Portfolio), lưu per-user | Toggle 6 section, layout override, permission gate | **P2** | ✅ |

### 3.2 — Discover & browse

| Module | Mô tả | Sub-features chính | Priority | Status |
|---|---|---|---|---|
| **GDS Workspace** | Catalog dashboard chính thống toàn org | **By studio** (folder/logo-wall) + **All dashboards** (bảng: search, filter Studio/Group, sort, pagination); drill studio→game→dashboard | **P0** | ✅ |
| Dashboards catalog | Duyệt toàn bộ dashboard (All Dashboards) | Folder nav, breadcrumb, pin | **P0** | ✅ |
| Metrics catalog | Danh mục metric chuẩn + định nghĩa | List, định nghĩa, owner | **P1** | 🟡 |
| Datasets / Tables catalog | Nguồn dữ liệu thô / bảng | List, schema, lineage | **P1** | 🟡 |
| Games browse | Duyệt theo game | Grid, per-game dashboards | **P1** | ✅ |
| Data Wiki / Knowledge | Docs, guideline, metric definitions, data sources | Category tabs, bài viết, search | **P1** | 🟡 |
| Blog / Announcements | Tin tức nền tảng, release notes | List, featured, category | **P2** | ✅ |

### 3.3 — Consume dashboards · *Understand*

| Module | Mô tả | Sub-features chính | Priority | Status |
|---|---|---|---|---|
| Dashboard Viewer (Game Dashboard 2.0) | Xem dashboard: filter, KPI, chart | Game/platform/country/server filter, apply/reset | **P0** | ✅ |
| Real-time Dashboard | Dashboard realtime auto-refresh | CCU/revenue/orders live | **P2** | 🟡 |
| Embedded dashboards | Nhúng dashboard ngoài (Looker/Metabase…) | Add embed, view embed | **P2** | 🟡 |
| Benchmark | So sánh chỉ số giữa game/studio | Report so sánh | **P2** | 🟡 |

### 3.4 — Create · *Create*

| Module | Mô tả | Sub-features chính | Priority | Status |
|---|---|---|---|---|
| Dashboard Builder | Tạo/sửa dashboard (kéo-thả, KPI, chart, MCP join) | Config, import JSON, currency, conditional format | **P0** | ✅ (app riêng) |
| **My Library** | Nơi user quản lý sản phẩm của mình: **Dashboards + Live Artifacts** | Grid/list, scope (My/Fav/GS1/Shared), + New, Edit/Rename/Delete/**Share to workspace** | **P0** | ✅ |
| Live Artifacts | Artifact vibe-code (gọi MCP), upload & xem | Upload artifact, badge Live·MCP, run | **P1** | 🟡 |
| Import / Export dashboard | Import/export config dashboard | Import JSON, export | **P2** | 🟡 |

### 3.5 — Collaborate & share · *Collaborate*

| Module | Mô tả | Sub-features chính | Priority | Status |
|---|---|---|---|---|
| Sharing & per-item permission | Chia sẻ dashboard/artifact, phân quyền từng item | Share modal, viewer/editor, email invite | **P0** | 🟡 |
| Favourites / Pins | Ghim dashboard/asset để truy cập nhanh | Pin toggle, pinned rail | **P1** | ✅ |
| Share to workspace | Đẩy asset sang workspace khác (GS1/GS2/FP&A/GPP) | Workspace picker, multi-select | **P1** | ✅ |

### 3.6 — Govern & admin · *Governance & Access (cross-cutting)*

| Module | Mô tả | Sub-features chính | Priority | Status |
|---|---|---|---|---|
| Access Management | Xin quyền game + cấp quyền (grant) | Request access flow, grant per game, approve | **P0** | ✅ |
| Permission Settings | Quản lý role & member | Danh sách member, role, invite | **P0** | ✅ |
| Workspace Settings | Tạo/quản lý workspace, thành viên | Workspace CRUD, members, roles | **P1** | ✅ |
| Dashboard Settings | Quản lý dashboard group, publish, embed config | Group, publish toggle, artifact/embed setting | **P1** | ✅ |
| Data Quality | Theo dõi chất lượng dữ liệu | Checks, status | **P2** | 🟡 |
| Monitoring / Health | Giám sát pipeline / hệ thống | DAG/pipeline, health | **P2** | 🟡 |

### 3.7 — Khác

| Module | Mô tả | Priority | Status |
|---|---|---|---|
| Data apps | Playground / tool tương tác | **P2** | ✅ |

---

## 4. Lộ trình theo Priority (đề xuất)

**Phase 1 — P0 (MVP core, dựng trước):**
App shell + nav · SSO/Auth · Account & user context · Global search · **Analytics Home** (+ KPI hero) · **GDS Workspace** + Dashboards catalog · **Dashboard Viewer** · **Dashboard Builder** · **My Library** · **Access Management** + Permission Settings · Sharing cơ bản.

**Phase 2 — P1 (giá trị cao, dựng sau):**
Ask AI · Notifications · Portfolio hero · Your interest/games · Explore · Empty-state onboarding · Metrics/Datasets catalog · Data Wiki · Live Artifacts · Favourites · Share to workspace · Workspace/Dashboard Settings.

**Phase 3 — P2 (nâng cao):**
Customize/Layout · Blog · Real-time · Embedded · Benchmark · Import/Export · Data Quality · Monitoring · Data apps.

---

## 5. Ghi chú & giả định

- Priority ở đây là **đề xuất theo giá trị MVP** — hãy chỉnh lại theo chiến lược thực tế của GDS.
- "Status" phản ánh **prototype hiện tại**, không phải sản phẩm production.
- Một số module trùng vai cần chốt ranh giới trước khi build:
  - **GDS Workspace** (catalog org, read-mostly) vs **My Library** (đồ cá nhân, quản lý) — đã tách vai, giữ nguyên.
  - **My Library** chốt chỉ chứa **Dashboards + Live Artifacts** (defer Excel/PDF/dataset/link tới khi có use case).
  - **All Dashboards** (folder browse cũ) vs **GDS Workspace › All dashboards** (bảng mới) — nên hợp nhất về 1.
- Cần bổ sung khi build thật: **bảng màu / design token** thống nhất (dashboard/dataset/metric/report), **bộ logo studio thật** (hiện là wordmark chữ), map **Location = studio→game→group** và **updated_at** thật từ BE.
