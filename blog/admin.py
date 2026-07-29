from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Author, Post

admin.site.register(Author)

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'published_on')
    search_fields = ('title', 'body')