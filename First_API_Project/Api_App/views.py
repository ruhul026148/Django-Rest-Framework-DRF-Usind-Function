from rest_framework.decorators import api_view
from rest_framework.response import Response
from Api_App.serializers import *
from Api_App.models import *


# Create your views here.
@api_view(['GET','POST'])
def student_list(request):
    if request.method == 'GET':
        student_data=StudentModel.objects.all()
        serializer_data=StudentSerializer(student_data, many=True)

        return Response({

            "success":True,
            "message":"Student Data Get Successfully",
            "data":serializer_data.data,
        })
    
    elif request.method == "POST":
        serializer_data=StudentSerializer(data = request.data)
        if serializer_data.is_valid():
            serializer_data.save()
            return Response({

                "success":True,
                "message":"Student Data Add Successfully",
                "data":serializer_data.data,
            })
        return Response({

            "success":False,
            "error":serializer_data.errors,
        })

# @api_view(['POST'])
# def add_student(request):
#     if request.method == "POST":
#         serializer_data=StudentSerializer(data = request.data)
#         if serializer_data.is_valid():
#             serializer_data.save()
#             return Response({

#                 "success":True,
#                 "message":"Student Data Get Successfully",
#                 "data":serializer_data.data,
#             })
#         return Response({

#             "success":False,
#             "error":serializer_data.errors,
#         })

@api_view(['GET','PUT','PATCH',"DELETE"])
def student_details(request,pk):
    try:
        student_data=StudentModel.objects.get(id=pk)
    except:
        return Response({

            "success":False,
            "message":"Student Data Not Found",
        })


    if request.method == "GET":
        
        serializer_data=StudentSerializer(student_data)

        return Response({

            "success":True,
            "message":"Student Data Get Successfully",
            "data":serializer_data.data,
        })
    elif request.method == "PATCH":
        serializer_data=StudentSerializer(student_data, data=request.data)
        if serializer_data.is_valid():
            serializer_data.save()
            return Response({

                "success":True,
                "message":"Student Data Updated Successfully",
                "data":serializer_data.data,
            })
        
    elif request.method == "DELETE":
        student_data.delete()
        return Response({

                "success":True,
                "message":"Student Data Delete Successfully",
                "data":[],
            })