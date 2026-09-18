from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User

from .forms import CustomUserCreationForm, CustomUserChangeForm


class CustomUserAdmin(UserAdmin):
    add_form = CustomUserCreationForm
    form = CustomUserChangeForm
    model = User

    list_display = ("email", "is_staff", "is_active",)
    list_filter = ("email", "is_staff", "is_active","is_superuser",)

    fieldsets = (
        ('Authentications', {
            "fields": (
                "email", "password"
            ),
        }),
        ('Permissions', {
            "fields": (
                "is_staff", "is_active", "is_superuser"
            ),
        }),
        ('group permissions', {
            "fields": (
                "groups","user_permissions"
            ),
        }),
        ('Important dates', {
            "fields": (
                'last_login',
            ),
        }),
    )

    add_fieldsets = (
        (None, {
            "classes": ("wide",),
            "fields": (
                "email",
                "password1",
                "password2",
                "is_staff",
                "is_active",
                "groups",
                "user_permissions"
            ),
        }),
    )

    search_fields = ("email",)
    ordering = ("email",)


admin.site.register(User, CustomUserAdmin)