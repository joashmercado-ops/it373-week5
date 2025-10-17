from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponseBadRequest
from django.contrib import messages
from django.urls import reverse
from pages.forms import PostForm
from .forms import CommentForm
from .models import Post

# ✅ View: Home Page
def home(request):
    ctx = {"title": "Home", "features": ["Django", "Templates", "Static files"]}
    return render(request, "home.html", ctx)

# ✅ View: About Page
def about(request):
    return render(request, "about.html", {"title": "About"})

# ✅ View: Hello Page
def hello(request, name):
    return render(request, "hello.html", {"name": name})

# ✅ View: Gallery Page
def gallery(request):
    images = ["img1.jpg", "img2.jpg", "img3.jpg"]
    return render(request, "gallery.html", {"images": images})

# ✅ View: 404 Page
def page_not_found_view(request, exception):
    return render(request, '404.html', status=404)

# ✅ View: 500 Page
def server_error_view(request):
    return render(request, '500.html', status=500)

# ✅ View: Post List
def post_list(request):
    posts = Post.objects.all()
    context = {
        'posts': posts,
        'title': 'Posts',
    }
    return render(request, 'post_list.html', context)

# ✅ View: Create Post
def post_create(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'New post created!')
            return redirect('post_list')
        messages.error(request, 'Please correct the errors below.')
    else:
        form = PostForm()
    return render(request, 'post_form.html', {'form': form})

# ✅ View: View Post + Comments (Main Fix)
def post_view(request, pk):
    post = get_object_or_404(Post, pk=pk)
    comments = post.comments.all().order_by('-created_at')

    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post
            comment.save()
            messages.success(request, "Your comment was added!")
            return redirect(reverse('post_view', args=[post.pk]))
        else:
            messages.error(request, "There was an error with your comment.")
    else:
        form = CommentForm()

    return render(request, 'post_view.html', {
        'post': post,
        'comments': comments,
        'form': form,
    })

# ✅ View: Update Post
def post_update(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if request.method == 'POST':
        form = PostForm(request.POST, instance=post)
        if form.is_valid():
            form.save()
            messages.success(request, 'Post updated!')
            return redirect('post_list')
        messages.error(request, 'Please correct the errors below.')
    else:
        form = PostForm(instance=post)
    return render(request, 'post_form.html', {'form': form})

# ✅ View: Delete Post
def post_delete(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if request.method == 'POST':
        post.delete()
        messages.success(request, f"Post '{post.title}' was deleted.")
        return redirect('post_list')
    return render(request, 'post_confirm_delete.html', {'post': post})
