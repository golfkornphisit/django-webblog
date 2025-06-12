from django.urls import path
from .views import panel, displayForm, insertBlog

urlpatterns = [
    path('',panel, name='panel' ),
    path('displayForm/', displayForm, name='displayForm' ),
    path('insertBlog/', insertBlog, name='insertBlog' ),
]

