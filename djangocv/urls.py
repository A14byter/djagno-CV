
from django.contrib import admin
from django.urls import path
from pdf.views import AddResuemView, ResumListView
urlpatterns = [
    path('admin/', admin.site.urls),
    path('add/' ,AddResuemView ,name='add'),
    path('list/', ResumListView ,name='list'),
]
 