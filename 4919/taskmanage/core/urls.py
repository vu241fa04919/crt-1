from django.urls import path
from .views import homepage , aboutpage , servicespage , contactpage
urlpatterns = [
    path("home/",homepage),
    path("about/",aboutpage),
    path("services/",servicespage),
    path("contact/",contactpage)
]