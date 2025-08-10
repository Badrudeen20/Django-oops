from django.urls import path
# from . import views
from .views import Dashboard,Modules,User,Permission,Sidebar,Post,Menu,Posts


app_name = 'master'
urlpatterns=[
  path('dashboard/', Dashboard.as_view(),name="dashboard"),
  path('administration/module/', Modules.as_view(),name="module"),
  path('administration/user/', User.as_view(),name="user"),
  path('administration/permission/', Permission.as_view(),name="permission"),
  path('website/post/', Post.as_view(),name="post"),
  path('website/menu/', Menu.as_view(),name="menu"),
  path('sidebar/', Sidebar.as_view(),name="sidebar"),
  
]