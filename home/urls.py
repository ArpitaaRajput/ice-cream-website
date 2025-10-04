from django.contrib import admin
from django.urls import path
from home import views
from django.conf.urls.static import static
from django.conf import settings



admin.site.site_header = "ADMIN"
admin.site.site_title = "Sweet Scoops "
admin.site.index_title = "Welcome to Admin Portal"

urlpatterns = [
   path("", views.index, name='home' ),
   path("about/", views.about, name='about' ),
   path("services/", views.services, name='services' ),
   path("contact/", views.contact, name='contact' ),
   path("search/", views.search, name='search')
   
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)