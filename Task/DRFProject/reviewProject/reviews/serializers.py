from rest_framework.serializers import ModelSerializer 
from .models import Feed, Comment 
from rest_framework import serializers
from django.contrib.auth.models import User

class FeedSerializer(ModelSerializer): 
    writer = serializers.ReadOnlyField(source = 'writer.username')

    class Meta:
        model = Feed 
        fields = [ 'id', 'title', 'content', 'writer' ] 

class CommentSerializer(ModelSerializer):
    writer = serializers.ReadOnlyField(source = 'writer.username')

    class Meta:
        model = Comment
        fields = [ 'id', 'comment', 'feed', 'writer' ] 