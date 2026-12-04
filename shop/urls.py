from django.contrib import admin
from django.urls import path, include
from . import views

urlpatterns = [
    path("", views.index, name ="ShopHome"),
    path("about/", views.about, name ="About"),
    path("contact/", views.contactUs, name ="Contact us"),
    path("tracker/", views.tracker, name ="Tracker"),
    path("search/", views.search, name ="Search"),
    path("productview/<int:myid>", views.productView, name ="Product View"),
    path("checkout/", views.checkout, name ="Checkout"),
]