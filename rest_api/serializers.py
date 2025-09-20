from rest_framework import serializers
from .models import Post

#class PostSerializer(serializers.Serializer):   
    # title = serializers.CharField(max_length=150)
    # author = serializers.CharField(max_length=100)
    # email = serializers.EmailField(default="")

    # def create(self, vadilate_date):
    #     return Post.objects.create(vadilate_date)
    
    # def update(self, instance, validated_date):
    #     instance.title = validated_date("title", validated_date.title)
    #     instance.author = validated_date("author", validated_date.author)
    #     instance.email = validated_date("email", validated_date.email)
    
class  PostSerializer(serializers.ModelSerializer): 
      class Meta:
            model = Post
            fields = ["title", "email", "author"]