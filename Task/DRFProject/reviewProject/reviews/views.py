# from django.shortcuts import render

# Create your views here.

from .models import Feed, Comment 
from .serializers import FeedSerializer, CommentSerializer 
from rest_framework.viewsets import ModelViewSet 

class FeedViewSet(ModelViewSet): 
    queryset = Feed.objects.all()
    serializer_class = FeedSerializer

    def perform_create(self, serializer): 
        serializer.save(writer = self.request.user)

class CommentViewSet(ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer

    def perform_create(self, serializer): 
        serializer.save(writer = self.request.user)

    def get_queryset(self, **kwargs): 
        id = self.kwargs['feed_id']
        return self.queryset.filter(feed=id)