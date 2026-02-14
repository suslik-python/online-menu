from django.urls import path
from .views import main_page, positions_page

urlpatterns = [
    path('', main_page, name="main_page"),
    path('positions/<int:id>/', positions_page, name="positions_page"  )
]
