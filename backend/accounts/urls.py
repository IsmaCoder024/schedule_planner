from django.urls import path
from . import views
from . import mutations


urlpatterns = [
    path('welcome/', views.index, name='welcome'),
    path('my_account/', views.user_account),
    # path('welcome/', views.index)
    path('accounts/', views.user_account, name='accounts'),    
    path('login/', views.login_view, name='login'),     
    
]