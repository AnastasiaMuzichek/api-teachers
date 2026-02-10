from rest_framework import serializers
from api.models import Teacher, Discipline, Student, ClassRoom

class DisciplineSerializer(serializers.ModelSerializer):
    class Meta:
        model = Discipline
        fields = '__all__'

class TeacherSerializer(serializers.ModelSerializer):
    class Meta:
        model = Teacher
        fields = '__all__'

class TeacherSearchSerializer(serializers.Serializer):
    name = serializers.CharField(required=False, min_length=3)
    discipline = serializers.CharField(required=False, min_length=3)
    empty = serializers.SerializerMethodField()

    def get_empty(self, obj):
        return not (obj.get('name') or obj.get('discipline')) 
    

class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = '__all__'

class StudentSearchSerializer(serializers.Serializer):
    name = serializers.CharField(required=False, min_length=3)
    estimation = serializers.IntegerField(required=False, min_value = 1, max_value = 5)
    empty = serializers.SerializerMethodField()

    def get_empty(self, obj):
        return not (obj.get('name') or obj.get('estimation')) 

class TeacherCreateSerializer(TeacherSerializer):
    students = serializers.PrimaryKeyRelatedField(queryset=Student.objects.all(), many=True)

class ClassRoomSerializer(serializers.ModelSerializer):
    name = serializers.CharField(source='student.name')
    surname = serializers.CharField(source='student.surname') 
    patronymic = serializers.CharField(source='student.patronymic')
    age = serializers.IntegerField(source='student.age')
    estimation = serializers.IntegerField(source='student.estimation')
    id = serializers.IntegerField(source='student.id')

    class Meta:
        model = ClassRoom
        exclude = ('teacher', 'student')

class TeacherDetailSerializer(TeacherSerializer):
    discipline = DisciplineSerializer(read_only=True)
    students = ClassRoomSerializer(many=True, read_only=True)
