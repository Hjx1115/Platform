from django.db import models
from django.utils import timezone


class Post(models.Model):  # 博客文章
    # 标题，最大长度 200
    title = models.CharField(max_length=200)

    # 内容，文本类型，没有长度限制
    content = models.TextField()

    # 发布时间，默认是当前时间
    created_date = models.DateTimeField(default=timezone.now)

    # 是否发布
    is_published = models.BooleanField(default=False)

    def __str__(self):
        return self.title  # 在管理后台显示标题
