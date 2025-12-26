from django.contrib import admin
from django.contrib.auth.models import User
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

from .models import Ticket, Company, UserProfile


# ==============================
# INLINE DO PROFILE (EMPRESA)
# ==============================
class UserProfileInline(admin.StackedInline):
    model = UserProfile
    can_delete = False
    verbose_name_plural = "Empresa vinculada"


# ==============================
# CUSTOM USER ADMIN
# ==============================
class UserAdmin(BaseUserAdmin):
    inlines = (UserProfileInline,)


# Re-registrar o User com o profile
admin.site.unregister(User)
admin.site.register(User, UserAdmin)


# ==============================
# TICKET ADMIN
# ==============================
@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'status',
        'priority',
        'company',
        'created_by',
        'created_at'
    )
    list_filter = ('status', 'priority', 'company')
    search_fields = ('title', 'description')
    ordering = ('-created_at',)


# ==============================
# COMPANY ADMIN
# ==============================
@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)
