from django.urls import  path 
from .import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', views.book_list, name='book_list'),
    path('create-book', views.book_create, name='create_book'),
    path('update-book/<int:pk>', views.update_book, name='update_book'),
    path('delete-book/<int:pk>', views.delete_book, name='delete_book'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

