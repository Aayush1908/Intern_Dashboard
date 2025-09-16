from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, GroupFeature

class CustomUserAdmin(UserAdmin):
    model = CustomUser
    list_display = ('username', 'email', 'group', 'is_staff')
    list_filter = ('group', 'is_staff', 'is_active')
    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        ('Personal info', {'fields': ('first_name', 'last_name', 'email')}),
        ('Group Settings', {'fields': ('group',)}),
        ('Verification', {'fields': ('is_verified', 'verification_token', 'otp', 'otp_created_at')}),
        ('Permissions', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Important dates', {'fields': ('last_login', 'date_joined')}),
    )
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'email', 'password1', 'password2', 'group'),
        }),
    )
    search_fields = ('username', 'email', 'group')
    ordering = ('username',)

class GroupFeatureAdmin(admin.ModelAdmin):
    list_display = ('group', 'has_records', 'has_agenda', 'has_documents')
    list_editable = ('has_records', 'has_agenda', 'has_documents')
    search_fields = ('group',)
    list_filter = ('has_records', 'has_agenda', 'has_documents')
    
    fieldsets = (
        ('Group', {
            'fields': ('group',)
        }),
        ('Feature Permissions', {
            'fields': ('has_records', 'has_agenda', 'has_documents'),
            'description': 'Control which features are available to this group'
        }),
    )

admin.site.register(CustomUser, CustomUserAdmin)
admin.site.register(GroupFeature, GroupFeatureAdmin)
