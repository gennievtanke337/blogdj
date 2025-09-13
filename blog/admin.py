from django.contrib import admin
from .models import Author, Post, Comment

class CommentInline(admin.TabularInline):
    model = Comment
    extra = 0

class PostAdmin(admin.ModelAdmin):
    list_display = ("title", "author", "published_date")
    inlines = [CommentInline]

admin.site.register(Author)
admin.site.register(Post, PostAdmin)
admin.site.register(Comment)

