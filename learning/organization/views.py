from django.shortcuts import render
from rest_framework.decorators import api_view
from django.http import JsonResponse
from .models import Organization
from .serializers import OrganizationSerializer





@api_view(['POST','GET'])
def organization_view(request):
    # get all attributes of request object 
    print(request.__dict__)
    if request.method == 'POST':
       serializer = OrganizationSerializer(data=request.data)
       serializer.is_valid(raise_exception=True)
       serializer.save()
    elif request.method == 'GET':
        organizations = Organization.objects.all()
        serializer = OrganizationSerializer(organizations, many=True)
        return JsonResponse(serializer.data, safe=False)


@api_view(['PATCH', 'DELETE','GET'])
def organization_detail_view(request, id):
    organization = Organization.objects.filter(id=id).first()

    if not organization:
        return JsonResponse({'message': 'Organization not found'}, status=404)

    if request.method == 'PATCH':
        name = request.data.get('name')
        description = request.data.get('description')
        if name:
            organization.name = name
        if description:
            organization.description = description
        organization.save()
        return JsonResponse({'message': 'Organization updated successfully'})

    elif request.method == 'DELETE':
        organization.delete()
        return JsonResponse({'message': 'Organization deleted successfully'})

    else:
        data = {'id': organization.id, 'name': organization.name, 'description': organization.description}
        return JsonResponse(organization)
