from django.urls import include, path

from users.views import AvatarView

urlpatterns = [
    path('users/me/avatar/', AvatarView.as_view(), name='user-avatar'),
    path('', include('djoser.urls')),
]
