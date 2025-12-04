from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, redirect, render

from .forms import CategoryForm, PostForm, CommentForm
from .models import Category, Post
from django.db.models import Q
from taggit.models import Tag


# ---------------------------
# КАТЕГОРИИ
# ---------------------------

def create_category(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = CategoryForm()

    return render(request, 'posts/create_category.html', {'form': form})

def post_search(request):
    query = request.GET.get('q', '').strip()
    posts = Post.objects.none()

    if query:
        posts = Post.objects.filter(
            Q(title__icontains=query) |
            Q(content__icontains=query) |
            Q(tags__name__icontains=query) |          # поиск по тегам
            Q(category__name__icontains=query)        # поиск по категориям
        ).distinct().order_by('-pub_date')

    return render(request, 'posts/post_search.html', {
        'posts': posts,
        'query': query
    })



def home(request):
    categories = Category.objects.all()
    return render(request, 'home.html', {'categories': categories})


# ---------------------------
# ПОСТЫ
# ---------------------------

def post_list(request):
    posts = Post.objects.all()
    paginator = Paginator(posts, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'posts/post_list.html', {'page_obj': page_obj})


def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    comments = post.comments.filter(approved=True)

    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post
            comment.save()
            return redirect('post_detail', pk=post.pk)
    else:
        form = CommentForm()

    return render(request, 'posts/post_detail.html', {
        'post': post,
        'comments': comments,
        'comment_form': form
    })


def create_post(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save()
            return redirect('post_detail', pk=post.pk)
    else:
        form = PostForm()

    return render(request, 'posts/create_post.html', {'form': form})


def delete_post(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if request.method == 'POST':
        post.delete()
        return redirect('post_list')

    return render(request, 'posts/delete_post.html', {'post': post})


def edit_post(request, pk):
    post = get_object_or_404(Post, pk=pk)

    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            form.save()
            return redirect('post_detail', pk=post.pk)
    else:
        form = PostForm(instance=post)

    return render(request, 'posts/edit_post.html', {
        'form': form,
        'post': post
    })


def posts_by_category(request, pk):
    category = get_object_or_404(Category, pk=pk)
    posts = category.posts.all()
    return render(request, 'posts/posts_by_category.html', {
        'category': category,
        'posts': posts
    })
def posts_by_tag(request, tag_slug):
    tag = get_object_or_404(Tag, slug=tag_slug)
    posts = Post.objects.filter(tags__in=[tag])

    return render(request, 'posts/posts_by_tag.html', {
        'tag': tag,
        'posts': posts
    })