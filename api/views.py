from django.db.models import Q
from django.shortcuts import get_object_or_404
from django.http import HttpResponse, HttpRequest
from rest_framework import status, viewsets
from rest_framework.response import Response
from rest_framework.decorators import action
from api.models import Teacher, Student, ClassRoom
from api.serializers import TeacherSerializer, TeacherCreateSerializer, TeacherDetailSerializer, StudentSerializer, ClassRoomSerializer, TeacherSearchSerializer, StudentSearchSerializer

class TeacherViewSet(viewsets.ViewSet):
    @action(detail=False, methods=['post'])
    def search(self, request):
        serializer = TeacherSearchSerializer(data=request.data)

        if serializer.is_valid():
            if serializer.data.get('empty'):
                return Response({
                    'teachers': [],
                    'success': True 
                })
            
            data = serializer.validated_data
            queryset = Teacher.objects.all()

            if data.get('name'):
                queryset = queryset.filter(
                    Q(name__contains=data['name']) | Q(surname__contains=data['name']) | Q(patronymic__contains=data['name'])
                )

            if data.get('discipline'):
                queryset = queryset.select_related('discipline').filter(discipline__discipline__contains=data['discipline'])

            serializer = TeacherSerializer(queryset, many=True)
            
            return Response({
                'teachers': serializer.data,
                'success': True 
            })
        else:
            return Response(serializer.errors,
                            status=status.HTTP_400_BAD_REQUEST)

    
    def create(self, request: HttpRequest):
        serializer = TeacherCreateSerializer(data=request.data)

        if serializer.is_valid():
            students = serializer.validated_data.pop('students')
            teacher = Teacher.objects.create(**serializer.validated_data)

            for student in students:
                ClassRoom.objects.create(teacher=teacher, student=student)

            return Response({
                'id': teacher.id,
                'success': True 
            })
        else:
            return Response(serializer.errors,
                            status=status.HTTP_400_BAD_REQUEST)

    def list(self, request):
        queryset = Teacher.objects.all()
        serializer = TeacherSerializer(queryset, many=True)
        return Response(serializer.data)

    def retrieve(self, request, pk=None):
        queryset = Teacher.objects.all()
        teacher = get_object_or_404(queryset, pk=pk)
        serializer = TeacherDetailSerializer(teacher)
        return Response(serializer.data)
    
    def destroy(self, request, pk=None):
        queryset = Teacher.objects.all()
        teacher = get_object_or_404(queryset, pk=pk)
        teacher.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    
    def update(self, request, pk=None):
        queryset = Teacher.objects.all()
        teacher = get_object_or_404(queryset, pk=pk)
        serializer = TeacherCreateSerializer(data=request.data)

        if serializer.is_valid():
            students = serializer.validated_data.pop('students')
            serializer.update(teacher, serializer.validated_data)

            if type(students) == list:
                teacher.students.all().delete()

                for student in students:
                    ClassRoom.objects.create(teacher=teacher, student=student)

            return Response({
                'id': teacher.id,
                'success': True 
            })
        else:
            return Response(serializer.errors,
                            status=status.HTTP_400_BAD_REQUEST)
        
    
    

class StudentViewSet(viewsets.ViewSet):
    @action(detail=False, methods=['post'])
    def search(self, request):
        serializer = StudentSearchSerializer(data=request.data)

        if serializer.is_valid():
            if serializer.data.get('empty'):
                return Response({
                    'students': [],
                    'success': True 
                })
            
            data = serializer.validated_data
            queryset = Student.objects.all()

            if data.get('name'):
                queryset = queryset.filter(
                    Q(name__contains=data['name']) | Q(surname__contains=data['name']) | Q(patronymic__contains=data['name'])
                )

            if data.get('estimation'):
                queryset = queryset.filter(estimation=data['estimation'])

            serializer = StudentSerializer(queryset, many=True)
            
            return Response({
                'students': serializer.data,
                'success': True 
            })
        else:
            return Response(serializer.errors,
                            status=status.HTTP_400_BAD_REQUEST)
        
    def create(self, request):
        serializer = StudentSerializer(data=request.data)

        if serializer.is_valid():
            student = Student.objects.create(**serializer.validated_data)

            return Response({
                'id': student.id,
                'success': True 
            })
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
    def list(self, request):
        queryset = Student.objects.all()
        serializer = StudentSerializer(queryset, many=True)
        return Response(serializer.data)
    
    def retrieve(self, request, pk=None):
        queryset = Student.objects.all()
        student = get_object_or_404(queryset, pk=pk)
        serializer = StudentSerializer(student)
        return Response(serializer.data)
    
    def destroy(self, request, pk=None):
        queryset = Student.objects.all()
        student = get_object_or_404(queryset, pk=pk)
        student.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

    def update(self, request, pk=None):
        queryset = Student.objects.all()
        student = get_object_or_404(queryset, pk=pk)
        serializer = StudentSerializer(data=request.data)

        if serializer.is_valid():
            serializer.update(student, serializer.validated_data)

            return Response({ "id": pk , **serializer.data,})
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        