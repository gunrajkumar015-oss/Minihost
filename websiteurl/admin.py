from django.contrib import admin
from .models import UserWebsite,supportTicket

@admin.register(UserWebsite)
class UserWebsite(admin.ModelAdmin):
    list_display=('site_name','unique_id','user','html_file','css_file','js_file','created_at')
    search_fields=('site_name','unique_id')

@admin.register(supportTicket)
class supportTicketadmin(admin.ModelAdmin):
    list_display=('subject','email','is_resolved','created_at')
    list_editable=('is_resolved',)


# Register your models here.
