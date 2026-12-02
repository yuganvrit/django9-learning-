from rest_framework import serializers
from .models import Organization,Instructor,Course




class InstructorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Instructor
        fields = "__all__"
  
class OrganizationSerializer(serializers.ModelSerializer):
    instructors = serializers.SerializerMethodField()
    class Meta:
        model = Organization
        fields = ['id', 'name', 'description', 'created_at', 'updated_at', 'instructors']

    def get_instructors(self, obj):
        instructors = obj.instructors.all()
        return InstructorSerializer(instructors, many=True).data

