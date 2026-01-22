from django.contrib import admin
from .models import Post


@admin.register(Post)  # 注册 Post 模型
class PostAdmin(admin.ModelAdmin):
    # 在列表页显示的字段
    list_display = ('title', 'created_date', 'is_published')

    # 添加搜索框
    search_fields = ('title', 'content')

    # 添加过滤器
    list_filter = ('is_published', 'created_date')
