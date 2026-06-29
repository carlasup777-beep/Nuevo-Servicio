from django.http import Http404
from rest_framework.authentication import TokenAuthentication, BasicAuthentication
from rest_framework.permissions import IsAuthenticated, DjangoModelPermissions
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.decorators import api_view
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import status, mixins, generics, filters, permissions
from rest_framework.pagination import PageNumberPagination
from stuApp.models import Student
from stuApp.serializers import studentSerializer

###################################### views basados en funciones ########################################
"""
# 
# @api_view (['GET', 'POST']) #DEcorador  decir cuales son los verbo htpp puede manejar los que estan debajo de:
# def student_list(request): #Funcion para lo que NO usa PK
#     if request.method == 'GET': #get global, leer
#         students = Student.objects.all() # queryset conjuntos de objetos
#         serializer = studentSerializer(students, many=True)
#         return Response(serializer.data)
# 
#     elif request.method == 'POST': #crear
#         serializer = studentSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT','DELETE'])
def student_detail(request, pk):#para lo que usa a pk
    try:
        student = Student.objects.get(pk=pk)

    except Student.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)


    if request.method == 'GET':
        serializer = studentSerializer(student)
        return Response(serializer.data, status=status.HTTP_200_OK)


    if request.method == 'PUT': # escribe en la base
        serializer = studentSerializer(student, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


    if request.method == 'DELETE':
        student.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
"""

###################################### views basados en clases ############################################
"""
class studentlist(APIView): ############ clase sin pk
    def get(self,request):
        students = Student.objects.all()
        serializer = studentSerializer(students, many=True)
        return Response(serializer.data)

    def post(self,request): # actualizar
        serializer = studentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class studentdetail (APIView): ############## clase que si tiene pk

    def get_object(self, pk):
        try:
            return Student.objects.get(pk=pk)
        except Student.DoesNotExist:
            raise Http404



    def get(self,request,pk):
        student = self.get_object(pk)
        serializer = studentSerializer(student)
        return Response(serializer.data,status=status.HTTP_200_OK)

    def put(self,request,pk):
        student = self.get_object(pk)
        serializer = studentSerializer(student, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self,request,pk):
       student = self.get_object(pk)
       student.delete()
       return Response(status=status.HTTP_204_NO_CONTENT)



########################################### MIXINS ########################################################

#####SO/N CLASES QUE ME PERMITE HACER LAS FUNCIONES DE FORMA MAS FACIL

class studentlist(mixins.ListModelMixin, mixins.CreateModelMixin,generics.GenericAPIView):
    queryset = Student.objects.all()
    serializer_class = studentSerializer
    def get(self, request):
        return self.list(request)
    def post(self, request):
        return self.create(request)

class studentdetail(mixins.RetrieveModelMixin,mixins.UpdateModelMixin,mixins.DestroyModelMixin,generics.GenericAPIView):
    queryset = Student.objects.all()
    serializer_class = studentSerializer
    def get(self, request, pk):
        return self.retrieve(request, pk)
    def put(self, request, pk):
        return self.update(request, pk)
    def delete(self, request, pk):
        return self.destroy(request, pk)
"""

################################### GENERIC VIEWS ########################################
class StudentPagination(PageNumberPagination):
    page_size = 4

class StudentList(generics.ListCreateAPIView):
    queryset = Student.objects.all()
    serializer_class = studentSerializer
    pagination_class = StudentPagination
    # filter_backends = [DjangoFilterBackend]
    # filterset_fields = ['name', 'score']
    # filter_backends = [filters.SearchFilter]
    # search_fields = ['id', '^name', 'score']
    # filter_backends = [filters.OrderingFilter]
    # ordering_fields = ['id', 'name']
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['id', 'name', 'score']
    authentication_classes = [BasicAuthentication]
    permission_classes = [IsAuthenticated, DjangoModelPermissions]

class StudentDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Student.objects.all()
    serializer_class = studentSerializer
    authentication_classes = [BasicAuthentication]
    permission_classes = [IsAuthenticated, DjangoModelPermissions]


