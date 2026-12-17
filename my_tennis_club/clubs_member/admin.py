from django.contrib import admin
from .models import members

class MemberAdmin(admin.ModelAdmin):
    list_display = ("first_name", "last_name")

admin.site.register(members, MemberAdmin)