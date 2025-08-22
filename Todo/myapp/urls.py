from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns=[
   path('',views.index,name="index"),
   path('add/',views.add_task,name='add_task'),
   path('Todo/',views.view_task,name='view_task'),
   path('complete/<int:pk>', views.complete_task, name="complete_task"),
   path('delete/<int:pk>', views.delete_task, name="delete_task"),
   path('edit/<int:pk>',views.edit_task,name="edit_task"),
   path('login/',auth_views.LoginView.as_view(template_name='login.html'),name='login'),
   path('logout/',auth_views.LogoutView.as_view(next_page='index'),name='logout')

]