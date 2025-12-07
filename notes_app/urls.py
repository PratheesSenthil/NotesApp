from django.urls import path
from . import views
urlpatterns=[
    path('',views.index,name='index'),
    path('add/',views.add_notes,name='add'),
    path('delete/<str:id>',views.delete_note,name='delete'),
    path('update/<str:id>',views.update_note,name='update'),
    path('view/<str:id>',views.view_note,name='view'),
    path('register/',views.register,name='register'),
    path('login/',views.login_view,name='login'),
    path('logout/',views.logout_view,name='logout')
]