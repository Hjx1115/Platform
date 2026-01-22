from django.shortcuts import render
from .models import Post  # 导入 Post 模型


def post_list(request):
    # 获取所有已发布的文章
    posts = Post.objects.filter(is_published=True)

    # 渲染模板
    return render(request, 'blog/post_list.html', {'posts': posts})


def post_detail(request, post_id):  # post_id 从 URL 获取
    try:
        post = Post.objects.get(id=post_id, is_published=True)
    except Post.DoesNotExist:
        # 如果文章不存在，返回404页面
        from django.http import Http404
        raise Http404("文章不存在")

    return render(request, 'blog/post_detail.html', {'post': post})
