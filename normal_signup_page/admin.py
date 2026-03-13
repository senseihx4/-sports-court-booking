from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.urls import reverse
from django.utils.html import format_html
from .models import User
from .models import Location
from .models import Court
from .models import BookedSlot
@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    list_display = (
        'location_name',
        'location_address',
        'location_city',
        'location_state',
        'court_type',
        'courts_link',
    )
    list_filter = ('location_city', 'location_state')
    search_fields = ('location_name', 'location_address', 'location_city', 'location_state')
    ordering = ('location_name', 'location_address', 'location_city', 'location_state')

    @admin.display(description='Courts')
    def courts_link(self, obj):
        url = reverse('admin:normal_signup_page_court_changelist')
        count = obj.court_set.count()
        return format_html('<a href="{}?location__id__exact={}">Courts ({})</a>', url, obj.id, count)


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ('email', 'username', 'first_name', 'last_name', 'user_type', 'is_staff', 'is_superuser', 'is_verified', 'is_active')
    list_filter = ('user_type', 'is_staff', 'is_superuser', 'is_verified', 'is_active')
    search_fields = ('email', 'username', 'first_name', 'last_name', 'phone_number')
    ordering = ('user_type', 'email')

    fieldsets = (
        (None, {'fields': ('email', 'password')}),
        ('Personal Info', {'fields': ('username', 'first_name', 'last_name', 'phone_number', 'age', 'dateof_birth', 'profile_picture')}),
        ('Role & Status', {'fields': ('user_type', 'is_active', 'is_staff', 'is_superuser', 'is_verified')}),
        ('Permissions', {'fields': ('groups', 'user_permissions')}),
    )
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'password1', 'password2', 'user_type', 'is_staff', 'is_superuser'),
        }),
    )
class BookedSlotInline(admin.TabularInline):
    model = BookedSlot
    extra = 0
    fields = ('date', 'slot')
    can_delete = True
    verbose_name = 'Booked Slot'
    verbose_name_plural = 'Booked Slots'


@admin.register(Court)
class CourtAdmin(admin.ModelAdmin):
    list_display = ('location', 'court_number', 'court_fee', 'court_image', 'tax_percentage', 'closing_time', 'opening_time', 'availability')
    list_filter = ('location', 'court_number', 'court_fee', 'tax_percentage', 'closing_time', 'opening_time', 'availability')
    search_fields = ('location', 'court_number', 'court_fee', 'tax_percentage', 'closing_time', 'opening_time', 'availability')
    ordering = ('location', 'court_number', 'court_fee', 'tax_percentage', 'closing_time', 'opening_time', 'availability')
    inlines = [BookedSlotInline]


@admin.register(BookedSlot)
class BookedSlotAdmin(admin.ModelAdmin):
    list_display = ('court', 'date', 'slot')
    list_filter = ('date', 'court__location')
    search_fields = ('court__court_number', 'slot')
    ordering = ('date', 'court')
    actions = ['unbook_slots']

    @admin.action(description='Unbook selected slots')
    def unbook_slots(self, request, queryset):
        count = queryset.count()
        queryset.delete()
        self.message_user(request, f'{count} slot(s) successfully unbooked.')
