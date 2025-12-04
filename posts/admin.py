from django.contrib import admin
from .models import Post, Category, Comment


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('author', 'post', 'created_at', 'approved')
    list_filter = ('approved', 'created_at')
    search_fields = ('author', 'content')

    # Можно менять approved прямо в списке
    list_editable = ('approved',)

    # Действие: массово одобрить комментарии
    actions = ['approve_comments']

    def approve_comments(self, request, queryset):
        queryset.update(approved=True)
    approve_comments.short_description = "Одобрить выбранные комментарии"


# Регистрация других моделей
admin.site.register(Post)
admin.site.register(Category)
