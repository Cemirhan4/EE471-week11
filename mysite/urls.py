from django.contrib import admin
from django.urls import include, path

from polls.views import hello

urlpatterns = [
    path("api/hello/", hello, name="hello"),
    path("polls/", include("polls.urls")),
    path("admin/", admin.site.urls),
]
