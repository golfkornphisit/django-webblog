from django.urls import path
from .views import index,blogDetail,searchCategory,searchWriter

urlpatterns = [
    path('',index),
    path('blogs/<int:id>',blogDetail, name='blogDetail'),
    path('blogs/category/<int:cat_id>', searchCategory, name='searchCategory'),      
    path('blogs/writer/<str:writer>', searchWriter, name='searchWriter'),      
]