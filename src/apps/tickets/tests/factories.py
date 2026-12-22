import factory
from django.core.files.uploadedfile import SimpleUploadedFile

from apps.accounts.models import Department, Role, User
from apps.tickets.models import Attachment, Category, Comment, Priority, Status, Ticket


class RoleFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Role
        django_get_or_create = ["name"]

    name = Role.CUSTOMER
    description = "Vai trò người dùng hệ thống"


class DepartmentFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Department
        django_get_or_create = ["name"]

    name = "IT Support"
    description = "Bộ phận hỗ trợ kỹ thuật"


class UserFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = User
        skip_postgeneration_save = True

    username = factory.Sequence(lambda n: f"user_{n}")
    full_name = factory.Faker("name", locale="vi_VN")
    email = factory.LazyAttribute(lambda o: f"{o.username}@ticketdesk.local")
    role = factory.SubFactory(RoleFactory)
    department = factory.SubFactory(DepartmentFactory)

    @factory.post_generation
    def password(self, create: bool, extracted: str | None, **kwargs) -> None:
        self.set_password(extracted or "testpass123")
        if create:
            self.save(update_fields=["password"])


class CategoryFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Category
        django_get_or_create = ["name"]

    name = "Phần mềm"
    description = "Sự cố phần mềm nội bộ"


class PriorityFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Priority
        django_get_or_create = ["level"]

    name = "Trung bình"
    level = 2
    description = "Mức độ ưu tiên tiêu chuẩn"


class StatusFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Status
        django_get_or_create = ["name"]

    name = Status.NEW
    description = "Ticket mới tạo"


class TicketFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Ticket

    title = factory.Sequence(lambda n: f"Sự cố hệ thống mẫu số {n}")
    description = factory.Faker("paragraph", locale="vi_VN")
    created_by = factory.SubFactory(UserFactory)
    category = factory.SubFactory(CategoryFactory)
    priority = factory.SubFactory(PriorityFactory)
    status = factory.SubFactory(StatusFactory)


class CommentFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Comment

    ticket = factory.SubFactory(TicketFactory)
    user = factory.SubFactory(UserFactory)
    content = factory.Faker("sentence", nb_words=8, locale="vi_VN")


class AttachmentFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Attachment

    ticket = factory.SubFactory(TicketFactory)
    uploaded_by = factory.SubFactory(UserFactory)
    file_name = "screenshot.png"
    file_path = factory.LazyFunction(
        lambda: SimpleUploadedFile("screenshot.png", b"fake-image-bytes", content_type="image/png")
    )
    file_type = "image/png"
    file_size = 16
