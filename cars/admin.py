from django.contrib import admin
from django.utils.html import format_html
from .models import LostCar

@admin.register(LostCar)
class LostCarAdmin(admin.ModelAdmin):
    list_display = (
        'owner_name',
        'car_name',
        'car_number',
        'missing_date',
        'show_image',
        'is_approved',
    )
    list_filter = ('is_approved', 'missing_date')
    search_fields = ('owner_name', 'car_name', 'car_number')
    actions = ['approve_reports', 'reject_reports']

    list_display = ('owner_name', 'car_name', 'car_number', 'missing_date', 'is_approved')
    list_filter = ('is_approved', 'missing_date')
    search_fields = ('owner_name', 'car_name', 'car_number')
    list_editable = ('is_approved',)












    #  Show car image thumbnail
    def show_image(self, obj):
        if obj.car_image:
            return format_html('<img src="{}" width="100" style="border-radius:8px"/>', obj.car_image.url)
        return "No Image"
    show_image.short_description = "Car Image"

    #  Approve multiple reports in one click
    def approve_reports(self, request, queryset):
        queryset.update(is_approved=True)
        self.message_user(request, "✅ Selected reports approved successfully.")
    approve_reports.short_description = "Approve selected reports"

    #  Reject multiple reports in one click
    def reject_reports(self, request, queryset):
        queryset.update(is_approved=False)
        self.message_user(request, "🚫 Selected reports rejected successfully.")
    reject_reports.short_description = "Reject selected reports"


    class LostCarAdmin(admin.ModelAdmin):
        list_display = ('car_name', 'owner_name', 'is_approved', 'pending_update')
        actions = ['approve_updates']

    def approve_updates(self, request, queryset):
        for car in queryset:
            if car.pending_update and car.temp_data:
                for field, value in car.temp_data.items():
                    setattr(car, field, value)
                car.temp_data = None
                car.pending_update = False
                car.is_approved = True
                car.save()
        self.message_user(request, "Selected updates approved successfully.")



