from rest_framework import serializers
from base.models import Todo

class TodoSerializer(serializers.ModelSerializer):
    text = serializers.CharField(
        required=True,        
        allow_blank=False,    
        max_length=20         
    )
    
    class Meta:
        model = Todo
        fields = "__all__"