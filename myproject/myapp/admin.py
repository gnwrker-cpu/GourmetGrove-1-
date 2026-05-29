from django.contrib import admin
from .models import Post

admin.site.site_header = "GourmetGrove administration"
# Register your models here.
@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['title', 'user', 'created_at','updated_at', 'image']