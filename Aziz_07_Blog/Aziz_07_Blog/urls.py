
from django.contrib import admin
from django.urls import path
from blog_app.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('profilepage/',profilepage,name='profilepage'),
    path('Registrationpage/',Registrationpage,name='Registrationpage'),
    path('loginpage/',loginpage,name='loginpage'),
    path('Logoutpage/',Logoutpage,name='Logoutpage'),
    path('categorypage/',categorypage,name='categorypage'),
    path('categoryViewpage/',categoryViewpage,name='categoryViewpage'),
    path('categoryEdit/<int:id>',categoryEdit,name='categoryEdit'),
    path('categoryDelete/<int:id>',categoryDelete,name='categoryDelete'),
    path('PostAdd/',PostAdd,name='PostAdd'),
    path('',blogPage,name='blogPage'),
    path('PostEdit/<int:id>',PostEdit,name='PostEdit'),
    path('PostDelete/<int:id>',PostDelete,name='PostDelete'),
    path('postsingleview/<int:id>',postsingleview,name='postsingleview'),
    path('CommentAdd/<int:id>',CommentAdd,name='CommentAdd'),
    path('CommentEdit/<int:id>',CommentEdit,name='CommentEdit'),
    path('CommentDelete/<int:id>',CommentDelete,name='CommentDelete'),
]
