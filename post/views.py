
from django.views.generic import (
    ListView,
    DeleteView,
    DetailView,
    CreateView,
    UpdateView
)
from .models import Post
from django.contrib.auth.models import User
from django.urls import reverse_lazy

# Create your views here.
class PostListView(ListView): #GET Request -> List
    # template_name attribute renders a specific html file
    template_name = "posts/list.html"
    # model attribute lets django know from which model (table) we want to retriieve the data
    model = Post
    # context_object_name attribute allows us to change the bariable on how we call it inside of the templates
    context_object_name = "post"


    #  ListView -> SELECT * FROM posts
    # DetailView -> SELECT * FROM posts WHERE id = ?

class PostDetailView(DetailView): # GET Request -> Detail
    template_name = "posts/detail.html"
    model = Post
    context_object_name = "single_post"

class PostCreateView(CreateView): # POST Request -> form (HTML)
    template_name = "posts/new.html"
    model = Post
    # fields attribute is a list that allows us to enable/disable the inputs to render in the html
    fields = ["title", "subtitle", "body"]

    def form_valid(self, form):
        form.instance.author = User.objects.last()
        print(form.instance)
        print(form)
        return super().form_valid(form)

class PostUpdateView(UpdateView): # POST Request -> filled form (HTML)
    template_name = "posts/edit.html"
    model = Post
    fields = ["title", "subtitle", "body"]

class PostDeleteView(DeleteView): 
    template_name = "posts/delete.html"
    model = Post
    success_url = reverse_lazy("post_list")