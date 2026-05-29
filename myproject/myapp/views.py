from django.shortcuts import render,redirect,get_object_or_404
from .models import Post
from django.contrib.auth.forms import UserCreationForm,AuthenticationForm
from django.contrib.auth import authenticate, login, logout
from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required
from .forms import PostForm
# Create your views here.
def home(request):
    query = request.GET.get('q')
    if query:
        blogs = Post.objects.filter(title__icontains=query).order_by('-created_at')
    else:
        blogs = Post.objects.all().order_by('-created_at')

    paginator = Paginator(blogs, 4)
    page_number = request.GET.get('page')
    ap = paginator.get_page(page_number)

    return render(request, 'myapp/home.html', {'ap': ap, 'query': query})
def index(request):
    return render(request, 'myapp/index.html')

def about(request):
    return render(request, 'myapp/about.html')


def contact(request):
    return render(request, 'myapp/contact.html')

def register(request):
    if request.method == "POST":
        f = UserCreationForm(request.POST)
        if f.is_valid():
            f.save()
            return redirect('thank')
    else:
        f = UserCreationForm()
    return render(request,'myapp/register.html',{'f':f})
def thank(request):
    return render(request,'myapp/thank.html')
def loginpage(request):
    if request.method == 'POST':
        f = AuthenticationForm(request, data=request.POST)
        if f.is_valid():
            un = f.cleaned_data.get('username')
            pd = f.cleaned_data.get('password')
            m = authenticate(username=un, password=pd)
            if m is not None:
                login(request, m)
                return redirect('dashboard')
    else:
        f = AuthenticationForm()
    return render(request, 'myapp/loginpage.html', {'f': f})
@login_required
def dashboard(request):
    user_blogs = Post.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'myapp/dashboard.html', {'user_blogs': user_blogs})

def logoutpage(request):
    logout(request)
    return redirect('/')


def blog_detail(request, blog_id):

    n = get_object_or_404(Post, id=blog_id)
    return render(request, 'myapp/blog_detail.html', {'n': n})


# Add Blog
@login_required
def add_blog(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            blog = form.save(commit=False)
            blog.user = request.user
            blog.save()
            return redirect('dashboard')
    else:
        form = PostForm()
    return render(request, 'myapp/add_blog.html', {'form': form})

# Edit Blog
@login_required
def edit_blog(request, blog_id):
    blog = get_object_or_404(Post, id=blog_id, user=request.user)
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES, instance=blog)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = PostForm(instance=blog)
    return render(request, 'myapp/edit_blog.html', {'form': form})

# Delete Blog
@login_required
def delete_blog(request, blog_id):
    blog = get_object_or_404(Post, id=blog_id, user=request.user)
    if request.method == 'POST':
        blog.delete()
        return redirect('dashboard')
    return render(request, 'myapp/delete_blog.html', {'blog': blog})
