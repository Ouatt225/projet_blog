from django.contrib import admin
from posts.models import BLogPost
# Register your models here.

class BLogPostAdmin(admin.ModelAdmin):
    list_display = ("title", "published", "on_created", "last_updated", "content",)
    list_editable = ("published",)



admin.site.register(BLogPost, BLogPostAdmin)