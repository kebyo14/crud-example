from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', views.record_list, name='record_list'), 
    path('edit/<int:record_id>/', views.edit_record, name='edit_record'),  
    path('delete/<int:record_id>/', views.delete_record, name='delete_record'),  
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)