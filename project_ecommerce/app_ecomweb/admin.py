from django.contrib import admin
from app_ecomweb.models import WebsiteSettings, CompanyDocument, MetaDescription


class AdminWebsettings(admin.ModelAdmin):
    list_display = (
        'site_name',
        'contact_email',
        'contact_phone',
        'company_name',
        'address',
        'created_at',
    )

    search_fields = (
        'site_name',
        'contact_email',
        'contact_phone',
    )

    list_filter = ('is_active',)

    ordering = ('-created_at',)


admin.site.register(WebsiteSettings, AdminWebsettings)
admin.site.register(MetaDescription)
admin.site.register(CompanyDocument)