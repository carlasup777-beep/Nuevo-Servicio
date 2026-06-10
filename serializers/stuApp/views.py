from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from stuApp.models import Student
from stuApp.serializers import studentSerializer

# Create your views here############
####################################### views basados en funciones ########################################


@api_view (['GET', 'POST']) #DEcorador  decir cuales son los verbo htpp puede manejar los que estan debajo de:
def student_list(request): #Funcion para lo que NO usa PK
    if request.method == 'GET': #get global, leer
        students = Student.objects.all() # queryset conjuntos de objetos
        serializer = studentSerializer(students, many=True)
        return Response(serializer.data)

    elif request.method == 'POST': #crear
        serializer = studentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT','DELETE'])
def student_detail(request, pk):
    try:
        student = Student.objects.get(pk=pk)

    except Student.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)


    if request.method == 'GET':
        serializer = studentSerializer(student)
        return Response(serializer.data, status=status.HTTP_200_OK)


    if request.method == 'PUT':
        serializer = studentSerializer(student, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


    if request.method == 'DELETE':
        student.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)