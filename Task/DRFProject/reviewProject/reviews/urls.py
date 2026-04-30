from rest_framework.routers import SimpleRouter 
from django.urls import path, include
from .views import FeedViewSet, CommentViewSet


feed_router = SimpleRouter(trailing_slash=False) 
feed_router.register('feeds', FeedViewSet, basename='feed')

comment_router = SimpleRouter(trailing_slash=False)
comment_router.register('comments', CommentViewSet, basename='comment')

urlpatterns = [
    path('', include(feed_router.urls)),
    path('feeds/<int:feed_id>/', include(comment_router.urls)),
]