from django.contrib import admin
from .models import Post

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'pub_date')         # что показывать в списке
    list_filter = ('pub_date',)                  # фильтры справа
    search_fields = ('title', 'content')         # поиск

