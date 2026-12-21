# Lộ Trình Học Chuyển Đổi: Từ Java / Spring Boot Sang Python / Django (`docs/learning/learning-roadmap.md`)

Tài liệu này được thiết kế riêng cho học viên đã có nền tảng **Java, Spring Boot, JPA, Kafka, SQL/PostgreSQL, Docker, Linux/Nginx**, giúp rút ngắn thời gian học cú pháp cơ bản và tập trung nắm bắt **sự khác biệt về triết lý thiết kế** của hệ sinh thái Python/Django.

---

## 1. Bảng đối chiếu tư duy: Java / Spring Boot ↔ Python / Django

| Mảng kỹ thuật | Thế giới Java / Spring Boot (Bạn đã biết) | Thế giới Python / Django (Cách tư duy đúng) | Cạm bẫy thường gặp khi chuyển sang Python/Django |
| :--- | :--- | :--- | :--- |
| **Ngôn ngữ & Kiểu dữ liệu** | Kiểu tĩnh bắt buộc khi biên dịch (Compile-time static typing); getter/setter/Lombok/record. | Kiểu động mạnh (Strong dynamic typing) kết hợp **Type Hints** + `@dataclass` + kiểm tra tĩnh bằng `mypy`/`ruff`. | Viết getter/setter thủ công `get_total()` thay vì dùng `@property`; dùng `except:` bắt toàn bộ lỗi mà không chỉ định loại exception. |
| **Quản lý gói & Build** | Maven (`pom.xml`) / Gradle (`build.gradle`), JAR/Classpath. | **`uv`** với chuẩn `pyproject.toml` + `uv.lock` + môi trường ảo cô lập (`.venv`) cho từng dự án. | Cài thư viện toàn cục (`pip install` ngoài virtualenv) gây xung đột phiên bản giữa các dự án. |
| **Tổ chức thành phần & DI** | IoC Container, `@Autowired` / Constructor Injection, Interface + Impl cho mọi tầng. | **Explicit Imports & Module System**: Python module vốn là singleton tự nhiên; tách `services.py` bằng hàm hoặc class gọn nhẹ, không tạo Interface rỗng dư thừa. | Overengineering: tạo `ITicketService`, `TicketServiceImpl`, `ITicketRepository` rườm rà không mang lại giá trị trong Python. |
| **Mô hình Web** | Spring MVC (`@Controller`, `@RestController`, Thymeleaf/JSON). | Django **MVT** (Model – View – Template) cho Web & **DRF** (`ViewSet` + `Serializer`) cho REST API. *(View của Django tương đương Controller của Spring!)* | Nhầm thuật ngữ: trong Django, **View** là nơi điều phối request/response, còn **Template** mới là tầng hiển thị giao diện. |
| **ORM & Truy vấn DB** | Spring Data JPA / Hibernate: **Data Mapper + Unit of Work** (`EntityManager`, dirty checking tự động lưu cuối transaction, `@OneToMany` lazy dễ nổ `LazyInitializationException`). | Django ORM: **Active Record + Lazy QuerySet** (`ticket.save()` tường minh; QuerySet nối chuỗi tùy ý chỉ bắn SQL khi evaluate; không có dirty checking ngầm). | Quên gọi `.save()` hoặc gọi `.save()` ghi đè toàn bộ cột thay vì `save(update_fields=[...])`; lặp qua quan hệ mà quên `select_related` / `prefetch_related` gây nổ hàng trăm query N+1. |
| **Transaction & Concurrency** | `@Transactional` trên method Service, `@Lock(PESSIMISTIC_WRITE)`. | `@transaction.atomic` (decorator hoặc context manager `with transaction.atomic():`) kết hợp `.select_for_update()`. | Đẩy Celery task ngay bên trong `transaction.atomic` mà không bọc `transaction.on_commit(...)` khiến worker đọc DB trước khi dữ liệu kịp commit! |
| **Bảo mật & Phân quyền** | Spring Security Filter Chain, `@PreAuthorize`, `SecurityContextHolder`. | `AuthenticationMiddleware` (`request.user`), CSRF Middleware, DRF ` authentication_classes` (`JWTAuthentication`), `permission_classes` + **lọc `get_queryset()`**. | Chỉ dùng `has_object_permission` mà quên lọc trong `get_queryset()`, dẫn đến action `list` trả lộ toàn bộ dữ liệu của khách hàng khác! |
| **Xử lý bất đồng bộ** | Kafka (Event streaming, topic/partition, consumer group giữ offset). | **Celery + Redis** (Distributed Task Queue: đẩy job nền gửi email/xuất Excel, retry tự động + **Celery Beat** tương đương `@Scheduled`). | Truyền nguyên object Django `Ticket` vào tham số Celery task thay vì truyền `ticket_id: int` (gây lỗi serialize hoặc dữ liệu cũ). |
| **Testing** | JUnit 5, Mockito, Testcontainers / H2, SpringMockMvc. | **`pytest` + `pytest-django` + `factory_boy`**: dùng hàm `test_*` ngắn gọn, fixture dạng tham số hàm, `assert` trực tiếp của Python, `APIClient`. | Viết class `TestCase` nặng nề kiểu JUnit 3 cũ hoặc dùng fixture JSON cứng khó bảo trì khi thêm cột vào Model. |

---

## 2. Phân bổ thời lượng học mỗi tuần (Theo Giáo trình Rainscales v2.0)
- **Thực hành dự án & Lý thuyết trọng tâm trong tuần:** Thứ Hai → Thứ Sáu theo các task trên `docs/progress/task-board.md`.
- **Tự học & Đọc tài liệu gốc ngoài giờ:** **3–4 giờ/tuần** (ưu tiên Official Docs của Python, Django, DRF, PostgreSQL, Celery, HTMX và các bài lab thực hành SQLBolt, Learn Git Branching).
- **Kiểm chứng kiến thức vào Thứ Sáu hằng tuần:**
  - Tuần 1 → Tuần 11: Trả lời đầy đủ **6 câu hỏi kiểm tra cuối tuần/tuần** (tổng cộng **66 câu hỏi**).
  - Tuần 12: Trả lời **5 câu hỏi hội đồng bảo vệ Capstone** trong phiên bảo vệ 30 phút.
