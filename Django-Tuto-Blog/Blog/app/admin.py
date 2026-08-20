from django.contrib import admin
from .models import Post

# modifier le visuel de la page admin 
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'slug', 'status', 'created_on')
    list_filter = ('status',)
    search_fields = ['title', 'content']

# Register your models here.
admin.site.register(Post, PostAdmin)