from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .serializers import TodoSerializer
from .models import Todo

@api_view(['GET'])
def getData(request):
    todos = Todo.objects.all().order_by('-created_at')
    serializer = TodoSerializer(todos, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)

@api_view(['POST'])
def addItem(request):
    serializer = TodoSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    error_message = serializer.errors.get('text', ['Invalid data'])[0]
    return Response({
        "error": {
            "code": "VALIDATION_ERROR",
            "message": error_message
        }
    }, status=400)