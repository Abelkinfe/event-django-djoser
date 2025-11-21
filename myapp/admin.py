from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Address, Event

# -------------------------------
# Custom User Admin
# -------------------------------
@admin.register(User)
class CustomUserAdmin(UserAdmin):
    model = User
    list_display = ('email', 'first_name', 'last_name', 'is_staff', 'is_active')
    list_filter = ('is_staff', 'is_active')
    ordering = ('email',)
    search_fields = ('email', 'first_name', 'last_name')

    fieldsets = (
        (None, {'fields': ('email', 'password')}),
        ('Personal info', {'fields': ('first_name', 'last_name', 'profile_image', 'fayda_front', 'fayda_back')}),
        ('Permissions', {'fields': ('is_staff', 'is_active', 'is_superuser', 'groups', 'user_permissions')}),
    )

    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'password1', 'password2', 'is_staff', 'is_active')}
        ),
    )


# -------------------------------
# Address Admin
# -------------------------------
@admin.register(Address)
class AddressAdmin(admin.ModelAdmin):
    list_display = ('city', 'region', 'home_address')
    search_fields = ('city', 'region')


# -------------------------------
# Event Admin
# -------------------------------
@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('title', 'location', 'start_time', 'end_time', 'event_creator')
    list_filter = ('title', 'start_time')
    search_fields = ('description', 'guest_fullname', 'guest_email')
    autocomplete_fields = ('location', 'event_creator')
