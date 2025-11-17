from django.urls import path 
from .views import home, create_view, delete, detail, update, login_view, register_view, forget_password


urlpatterns = [
	path('', home, name='home'), 
	path('register/', register_view, name='register'),
	path('forget_pas/', forget_password, name='forget'),
	path('login/', login_view, name='login'),
	path('create/', create_view, name='create'), 
	path('delete/<int:id>', delete, name='delete'), 
	path('detail/<int:id>', detail, name='detail'), 
	path('update/<int:id>', update, name='update')
]