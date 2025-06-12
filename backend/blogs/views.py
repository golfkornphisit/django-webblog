from django.shortcuts import render
from django.http import HttpResponse
# ดึงโมเดล Category จากแอปพลิเคชัน category
from category.models import Category
from .models import Blogs
from django.core.paginator import Paginator, EmptyPage, InvalidPage

# Create your views here.
def index(request):
    categories = Category.objects.all()
    blogs = Blogs.objects.all()
    lastest = Blogs.objects.order_by('-created_at')[:2]  # Get the latest 2 blogs
    
    # บทความยอดนิยม
    popular = Blogs.objects.all().order_by('-views')[:3]  # Get the top 2 blogs by views
    
    # บทความแนะนำ
    suggestion = Blogs.objects.all().order_by('views')[:3]  # Get the top 2 blogs by views
    
    # Pagination
    paginator = Paginator(blogs, 4)  # Show 2 blogs per page
    try:
        page = int(request.GET.get('page', 1))
    except :
        page = 1
        
    try:
        blogPerpage = paginator.page(page)
    except  (EmptyPage, InvalidPage):
        blogPerpage = paginator.page(paginator.num_pages)
        
    return render(request, "frontend/index.html", {'categories': categories, 'blogs': blogPerpage, 'lastest': lastest, 'popular': popular, 'suggestion': suggestion})

def blogDetail(request, id):
    categories = Category.objects.all()
    
    # บทความยอดนิยม
    popular = Blogs.objects.all().order_by('-views')[:3]  # Get the top 2 blogs by views
    
        # บทความแนะนำ
    suggestion = Blogs.objects.all().order_by('views')[:3]  # Get the top 2 blogs by views
    
    singleBlog = Blogs.objects.get(id=id)  # Fetch the blog by id
    singleBlog.views = singleBlog.views + 1  # Increment the view count
    singleBlog.save()  # Save the updated view count
    return render(request, "frontend/blogDetail.html", {'blog': singleBlog, 'categories': categories, 'popular': popular, 'suggestion': suggestion})

def searchCategory(request, cat_id):
    categories = Category.objects.all()
    blogs = Blogs.objects.filter(category_id=cat_id)
   
   # บทความยอดนิยม
    popular = Blogs.objects.all().order_by('-views')[:3]  # Get the top 2 blogs by views
    
        # บทความแนะนำ
    suggestion = Blogs.objects.all().order_by('views')[:3]  # Get the top 2 blogs by views
    categoryName = Category.objects.get(id=cat_id)  # Fetch the category by id
   
    return render(request, "frontend/searchCategory.html", {'blogs': blogs, 'categories': categories, 'popular': popular, 'suggestion': suggestion, 'categoryName': categoryName})
    
def searchWriter(request, writer):
   blogs = Blogs.objects.filter(writer=writer)
   categories = Category.objects.all()
   
   # บทความยอดนิยม
   popular = Blogs.objects.all().order_by('-views')[:3]  # Get the top 2 blogs by views
    
        # บทความแนะนำ
   suggestion = Blogs.objects.all().order_by('views')[:3]  # Get the top 2 blogs by views
   
   return render(request, "frontend/searchWriter.html", {'blogs': blogs, 'categories': categories, 'popular': popular, 'suggestion': suggestion, 'writer': writer})
    
    