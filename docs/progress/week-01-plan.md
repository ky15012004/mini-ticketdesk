# Kế Hoạch Chi Tiết Tuần 01 — Công Cụ Và Nền Tảng Làm Việc (`docs/progress/week-01-plan.md`)

- **Giai đoạn:** Giai đoạn 1 · Nền tảng & Phân tích
- **Tham chiếu giáo trình:** Mục 5 — Tuần 01 (*Giáo trình Rainscales Full-stack Python/Django v2.0 — 10/2026*)
- **Trạng thái tuần:** `IN_PROGRESS`

---

## 1. Mục tiêu Tuần 01
1. Chuẩn hóa quy trình làm việc hằng ngày theo mô hình Sprint của giáo trình (nhánh `main ← develop ← feature/*`, Conventional Commits, rebase sạch lịch sử, mở và review Pull Request).
2. Nắm vững nhóm lệnh Linux/Terminal cốt lõi phục vụ quản trị server và phát triển backend.
3. Viết code **Python 3.12 chuẩn mực (Pythonic)** dành cho người chuyển từ Java sang: Type Hints, `@dataclass`, `@property`, `pathlib`, xử lý ngoại lệ cụ thể và `logging` thay cho `print`.
4. Thiết lập chuỗi kiểm soát chất lượng tự động ngay từ dòng code đầu tiên: `pytest`, `ruff` và `pre-commit`.

---

## 2. Lịch thực hiện từ Thứ Hai đến Thứ Sáu & Tự học ngoài giờ

| Ngày trong Sprint | Trọng tâm công việc | Mã Task | Sản phẩm đầu ra trong ngày |
| :--- | :--- | :---: | :--- |
| **Thứ Hai** | Onboarding quy trình Sprint, thiết lập biến môi trường `.venv` an toàn ngoài OneDrive & rà soát 20 lệnh Linux Terminal. | `W01-T01` | Nắm chắc 20 lệnh terminal & quy tắc đặt câu hỏi kỹ thuật (quy tắc 30 phút). |
| **Thứ Ba** | Khởi tạo Git repo, đẩy nhánh `main` & `develop` lên GitHub (`ky15012004`), luyện `merge` vs `rebase` và xử lý xung đột. | `W01-T02` | Repository GitHub có `main`, `develop` và thực hành giải quyết conflict thành công. |
| **Thứ Tư** | Python vững (Type Hints, `@dataclass`, `logging`, `pathlib`, Exception); viết bài tập CLI đọc file CSV, tổng hợp và xuất báo cáo. | `W01-T03` | Module CLI đọc CSV chạy đúng với dữ liệu mẫu & bỏ qua dòng lỗi an toàn. |
| **Thứ Năm** | Cấu hình `pyproject.toml`, `pytest`, `ruff` và `.pre-commit-config.yaml`; viết bộ unit test cho CLI (bao gồm dòng dữ liệu lỗi). | `W01-T04` | Bộ test `pytest` xanh 100%, `pre-commit` tự động chặn code sai chuẩn khi commit. |
| **Thứ Sáu** | Mở Pull Request đầu tiên vào `develop`, nhận Code Review từ Mentor, sửa theo góp ý, merge PR; trả lời 6 câu hỏi kiểm tra & lập báo cáo tuần. | `W01-T05`, `W01-T06` | PR #1 được merge vào `develop` + Báo cáo `docs/progress/weekly-reports/week-01.md`. |

- **Tự học ngoài giờ (3–4 giờ/tuần theo giáo trình):**
  - Luyện trực quan trên [Learn Git Branching](https://learngitbranching.js.org/) (đặc biệt phần `rebase` & `interactive rebase`).
  - Ôn nhanh [Linux Journey – Command Line](https://linuxjourney.com/) hoặc thử vài màn đầu [OverTheWire Bandit](https://overthewire.org/wargames/bandit/).
  - Luyện 2–3 bài ngắn trên [Exercism – Python Track](https://exercism.org/tracks/python) để quen idiom Pythonic.

---

## 3. Đặc tả chi tiết từng Task (Chuẩn 10 thuộc tính)

### `W01-T01`: Onboarding Sprint, Cấu hình `.venv` an toàn & Linux Terminal
- **Mục tiêu:** Chuẩn hóa môi trường thực thi `uv` không xung đột với OneDrive và làm chủ 20 lệnh terminal dùng hằng ngày trên Linux/VPS.
- **Nội dung kiến thức:** Quy trình Sprint, quy tắc 30 phút khi hỏi kỹ thuật, biến môi trường `UV_PROJECT_ENVIRONMENT`, phân quyền file Linux (`chmod 600`), điều hướng và lọc log (`grep`, `tail`, `less`).
- **Công việc thực hành:** Cấu hình `UV_PROJECT_ENVIRONMENT` cho dự án; đối chiếu khác biệt PowerShell (local) và Bash (Linux container/VPS); chạy kiểm tra thao tác lọc file log mẫu.
- **File / Module liên quan:** `docs/learning/python-notes.md`, `docs/setup/commands.md`.
- **Sản phẩm đầu ra:** Biến môi trường `.venv` tách khỏi OneDrive hoạt động mượt + ghi chú tóm tắt lệnh Linux.
- **Tiêu chí hoàn thành:** Giải thích và thực hiện đúng thao tác phân quyền khóa SSH, lọc dòng lỗi trong file log và sử dụng `uv` với môi trường ảo ngoài OneDrive.
- **Thời gian dự kiến:** 1.5h – 2h.
- **Trạng thái:** `IN_PROGRESS`.

### `W01-T02`: Thiết lập Git Repository, Nhánh `main`/`develop` & Thực hành Rebase/Conflict
- **Mục tiêu:** Đưa toàn bộ dự án lên GitHub với luồng nhánh chuẩn của giáo trình và thành thạo thao tác rebase/giải quyết xung đột.
- **Nội dung kiến thức:** Mô hình nhánh `main ← develop ← feature/TD-*`, chuẩn **Conventional Commits**, bản chất sự khác nhau giữa `git merge` và `git rebase`, quy tắc vàng "không rebase nhánh dùng chung".
- **Công việc thực hành:** `git init`, kiểm tra `.gitignore` (không lọt `.env`), tạo commit khởi tạo chuẩn Conventional Commits, đẩy `main` và `develop` lên GitHub qua SSH (`git@github.com:ky15012004/...`), thực hành mô phỏng và xử lý 1 xung đột rebase/merge.
- **File / Module liên quan:** `.gitignore`, `.github/pull_request_template.md`, Git repository.
- **Sản phẩm đầu ra:** Remote GitHub repository có đủ nhánh `main` và `develop` đồng bộ.
- **Tiêu chí hoàn thành:** `git branch -a` và GitHub hiển thị `main` + `develop`, lịch sử commit đúng chuẩn Conventional Commits.
- **Thời gian dự kiến:** 2h – 2.5h.
- **Trạng thái:** `IN_PROGRESS`.

### `W01-T03`: Xây dựng CLI Python đọc CSV, tổng hợp & xuất báo cáo
- **Mục tiêu:** Viết ứng dụng Python đầu tiên theo chuẩn Senior (rõ kiểu dữ liệu, tách hàm sạch, xử lý lỗi và ghi log bài bản).
- **Nội dung kiến thức:** Type Hints (`list[Sale]`, `Path`), `@dataclass` & `@property` (đối chiếu với Java `record`/Lombok), `csv.DictReader`, `argparse` CLI, `logging` vs `print`, bắt exception cụ thể `(KeyError, ValueError)`.
- **Công việc thực hành:** Tạo nhánh `feature/TD-01-csv-report-cli` từ `develop`; khởi tạo `pyproject.toml` (Python 3.12); viết module đọc file CSV dữ liệu (ví dụ báo cáo doanh thu/ticket mẫu), bỏ qua dòng bẩn kèm `logger.warning`, tổng hợp số liệu và xuất kết quả qua CLI.
- **File / Module liên quan:** `pyproject.toml`, `src/csv_cli/` (hoặc module bài tập Tuần 1 trong nhánh feature).
- **Sản phẩm đầu ra:** Công cụ CLI Python chạy được từ dòng lệnh với file CSV mẫu (có cả dòng hợp lệ và dòng lỗi).
- **Tiêu chí hoàn thành:** Chạy CLI cho kết quả tổng hợp chính xác, không dùng `print` cho cảnh báo lỗi, không dùng bare `except:`.
- **Thời gian dự kiến:** 3h.
- **Trạng thái:** `TODO`.

### `W01-T04`: Viết Unit Test bằng `pytest` & Cấu hình `ruff` + `pre-commit`
- **Mục tiêu:** Đảm bảo code CLI có kiểm thử tự động cho cả luồng đúng lẫn luồng lỗi, và tự động kiểm tra chuẩn code trước mỗi lần commit.
- **Nội dung kiến thức:** `pytest` assertions & built-in fixture `tmp_path` (đối chiếu với JUnit 5 `@TempDir`), cấu hình Ruff trong `pyproject.toml`, cơ chế Git hooks với `pre-commit` (`ruff-check` & `ruff-format`).
- **Công việc thực hành:** Cài dev dependencies (`pytest`, `ruff`, `pre-commit`); viết `tests/test_*.py` kiểm tra tính toán, tổng hợp và bỏ qua dòng CSV lỗi; tạo `.pre-commit-config.yaml`, cài hook `pre-commit install` và chạy `pre-commit run --all-files`.
- **File / Module liên quan:** `pyproject.toml`, `.pre-commit-config.yaml`, `tests/`.
- **Sản phẩm đầu ra:** Bộ test `pytest` xanh và hook `pre-commit` hoạt động tự động mỗi khi `git commit`.
- **Tiêu chí hoàn thành:** `uv run pytest` pass 100%, `uv run ruff check .` và `pre-commit` pass không còn cảnh báo.
- **Thời gian dự kiến:** 2.5h.
- **Trạng thái:** `TODO`.

### `W01-T05`: Mở Pull Request đầu tiên, Code Review & Merge vào `develop`
- **Mục tiêu:** Đi trọn vòng đời một ticket theo chuẩn Definition of Done của giáo trình.
- **Nội dung kiến thức:** Rebase nhánh feature lên `origin/develop` trước khi mở PR, điền checklist PR template, cách nhận và phản hồi code review chuyên nghiệp.
- **Công việc thực hành:** Đẩy nhánh `feature/TD-01-csv-report-cli` lên GitHub, mở PR vào `develop`, gửi code/PR để Mentor review chi tiết, refactor theo góp ý và merge PR.
- **File / Module liên quan:** Pull Request trên GitHub, `docs/progress/review/code-review.md`.
- **Sản phẩm đầu ra:** PR đầu tiên được duyệt và merge sạch vào nhánh `develop`.
- **Tiêu chí hoàn thành:** Đạt các mục tương ứng trong Definition of Done, không còn review comment mở.
- **Thời gian dự kiến:** 1.5h.
- **Trạng thái:** `TODO`.

### `W01-T06`: Kiểm tra 6 câu hỏi cuối Tuần 1, Retro & Báo cáo `week-01.md`
- **Mục tiêu:** Hệ thống hóa toàn bộ kiến thức Tuần 1 và xuất báo cáo tiến độ chuẩn 12 mục.
- **Nội dung kiến thức & 6 câu hỏi kiểm tra bắt buộc của giáo trình:**
  1. `git merge` và `git rebase` khác nhau thế nào? Khi nào không được rebase?
  2. Vì sao mỗi dự án cần một virtualenv riêng?
  3. Lệnh `chmod 600 ~/.ssh/id_ed25519` có ý nghĩa gì?
  4. Một commit message tốt gồm những gì?
  5. Vì sao dùng `logging` thay cho `print`?
  6. Khi bị bế tắc, bạn cần gửi gì cho mentor?
- **Sản phẩm đầu ra:** Kết quả trả lời 6 câu hỏi trong `weekly-assessment.md` + File báo cáo hoàn chỉnh `docs/progress/weekly-reports/week-01.md`.
- **Thời gian dự kiến:** 1.5h.
- **Trạng thái:** `TODO`.
