from django.contrib import admin
from .models import CustomUser, ExchangeHistory


@admin.register(CustomUser)
class CustomUserAdmin(admin.ModelAdmin):
    list_display = ("email", "is_staff", "is_active", "created_at")
    search_fields = ("email",)
    ordering = ("email",)
    
    
    from .models import ExchangeHistory


@admin.register(ExchangeHistory)
class ExchangeHistoryAdmin(admin.ModelAdmin):
    list_display = (
        "user",
        "from_currency",
        "to_currency",
        "original_amount",
        "converted_amount",
        "exchange_rate",
        "created_at",
    )

    list_filter = ("from_currency", "to_currency")