from django.urls import path
#now import the views.py file into this code
# from . import views
from .views import Home,Login,Signup,Menubar,Detail,Category

app_name = 'project'
urlpatterns=[
  path('',Home.as_view(),name="home"),
  path('login',Login.as_view(),name="login"),
  path('signup',Signup.as_view(),name="signup"),
  path('menubar',Menubar.as_view(),name="menubar"),
  path('detail/<str:Link>/',Detail.as_view(),name="detail"),
  path('category/<path:params>/', Category.as_view()),
  path('<str:Link>',Home.as_view())
]