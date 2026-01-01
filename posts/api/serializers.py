# posts/api/serializers.py

from rest_framework import serializers
from django.contrib.auth import get_user_model 
from posts.models import Post

User = get_user_model() 

class AuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model = User 
        fields = ('username', 'first_name', 'last_name')

class PostSerializer(serializers.ModelSerializer):
    # 👇 تغییر ۱: author را فقط برای خواندن (read_only) نگه می‌داریم
    author = AuthorSerializer(read_only=True)
    
    # 👇 تغییر ۲: فیلد author_id حذف می‌شود. این فیلد نباید از کاربر گرفته شود.
    # author_id = serializers.PrimaryKeyRelatedField(...) <-- این خط را حذف کنید.

    class Meta:
        model = Post
        fields = (
            'id', 
            'title', 
            'body', 
            'created_at', 
            'is_published',
            'author',
            # 'author_id', <-- این را از fields حذف کنید
        )
        read_only_fields = ('created_at',)