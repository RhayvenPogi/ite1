from django.urls import path
from myapp_wdb import views


urlpatterns= [
    path('', views.renderIndex),
    path('addUser', views.fetchFromForm),
    path('deleteUser', views.deleteUser),
    path('updateUser', views.updatePage),
    path('updateInfo',views.updateInformation)
]