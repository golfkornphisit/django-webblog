from django.shortcuts import redirect, render
from blogs.models import Blogs
from django.db.models import Sum
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import auth
from category.models import Category
from django.core.files.storage import FileSystemStorage
from django.contrib import messages

# Create your views here.
# check login status and display writer panel
@login_required(login_url='member')
def panel(request):
    writer = auth.get_user(request)
    blogs = Blogs.objects.filter(writer=writer)
    blogCount = blogs.count()
    totalView = Blogs.objects.filter(writer=writer).aggregate(Sum('views'))
    
    return render(request, 'backend/index.html',{'blogs': blogs, 'writer': writer, 'blogCount': blogCount, 'totalView': totalView})

@login_required(login_url='member')
def displayForm(request):
    writer = auth.get_user(request)
    blogs = Blogs.objects.filter(writer=writer)
    blogCount = blogs.count()
    totalView = Blogs.objects.filter(writer=writer).aggregate(Sum('views'))
    categories = Category.objects.all()
    return render(request, 'backend/blogForm.html', {'blogs': blogs, 'writer': writer, 'blogCount': blogCount, 'totalView': totalView, 'categories': categories})

@login_required(login_url='member')
def insertBlog(request):
    try:
        
        if request.method == 'POST' and request.FILES['image']:        
            datafile = request.FILES.get('image')
            name = request.POST.get('name')
            category = request.POST.get('category')
            description = request.POST.get('description')
            content = request.POST.get('content')
            writer = auth.get_user(request)
            # ตรวจสอบประเภทไฟล์         
            if str(datafile.content_type).startswith('image'):
            #อัพโหลดไฟล์
                fs = FileSystemStorage()
                img_url = 'blogImages/' + datafile.name
                filename = fs.save(img_url, datafile)
                blog = Blogs.objects.create(
                    name=name, 
                    category_id=category, 
                    description=description, 
                    content=content,
                    writer=writer, 
                    image=img_url
            )
                blog.save()
                messages.success(request, 'Blog post created successfully!')
                return redirect('displayForm')
            else:
                messages.error(request, 'Invalid file type. Please upload an image.')
                return redirect('displayForm')
    except:
        return redirect('displayForm')
