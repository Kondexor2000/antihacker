from django.contrib import admin
from django.contrib import messages

from .models import BackupEvent, LoginLog, ProjectMetadata


@admin.register(ProjectMetadata)
class ProjectMetadataAdmin(admin.ModelAdmin):
    list_display = ("project_name", "may_support_military", "is_published")
    list_filter = ("may_support_military", "is_published")
    search_fields = ("project_name", "military_support_rationale")

    def save_model(self, request, obj, form, change):
        requested_publication = bool(request.POST.get("is_published"))
        super().save_model(request, obj, form, change)
        if requested_publication and not obj.is_published:
            self.message_user(
                request,
                "Antiscam oznaczył treść jako podejrzaną lub skaner jest niedostępny. Wpis nie został opublikowany.",
                level=messages.WARNING,
            )


@admin.register(LoginLog)
class LoginLogAdmin(admin.ModelAdmin):
    list_display = ("user", "ip_address", "created_at")
    list_filter = ("created_at",)
    search_fields = ("user__username", "ip_address")


@admin.register(BackupEvent)
class BackupEventAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "user",
        "status",
        "attempts",
        "next_attempt_at",
        "created_at",
    )
    list_filter = ("status", "created_at")
    search_fields = ("user__username", "ip_address", "error_message")
    readonly_fields = (
        "user",
        "ip_address",
        "status",
        "attempts",
        "error_message",
        "next_attempt_at",
        "created_at",
        "updated_at",
    )
