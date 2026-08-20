from django.shortcuts import render
from django.views import generic
from .models import Post

# Create your views here.

class PostList(generic.ListView):
    queryset = Post.objects.filter(status=1).order_by('-created_on')
    template_name = 'index.html'

class DetailsViewPost(generic.DetailView):
    model = Post
    template_name = 'post_details.html'

def dashboard(request, *args, **kwargs):
    """
    Renders the dashboard page.
    """
    return render(request, 'index.html')