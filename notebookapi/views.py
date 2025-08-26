from django.shortcuts import render, get_object_or_404
from rest_framework import generics, status
from rest_framework.views import APIView
from .serializers import NotebookSerializer
from .models import Notebook
from rest_framework.response import Response
# Create your views here.

class NotebookListApiView(generics.ListAPIView):
    queryset = Notebook.objects.all()
    serializer_class = NotebookSerializer

class NotebookDeleteApiView(generics.DestroyAPIView):
    queryset = Notebook.objects.all()
    serializer_class = NotebookSerializer

class NotebookCreateApiView(APIView):
    def post(self, request):
        dataX = request.data
        serializer = NotebookSerializer(data = dataX)
        if serializer.is_valid():
            serializer.save()
            info = {
                'status' : 'It saved to database',
                'note' : dataX
            }
            return Response(info, status=status.HTTP_200_OK)

class NotebookUpdateApiView(APIView):
    def put(self, request, pk):
        note = get_object_or_404(Notebook, pk=pk)
        serializer = NotebookSerializer(note, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def patch(self, request, pk):
        try:
            note = Notebook.objects.get(id=pk)
            serializer = NotebookSerializer(note, data=request.data, partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_200_OK)
        except:
            return Response({"There is error in your serializer"})

class NotebookDetailAPiVIew(APIView):
    def get(self,request,pk):
        note = get_object_or_404(Notebook, pk=pk)
        serializer = NotebookSerializer(note).data
        info = {
            'status' : 'All about this note',
            'note' : serializer
        }
        return Response(info, status=status.HTTP_200_OK)

class NotebookMixedApiView(APIView):
    def get(self, request, pk):
        note = get_object_or_404(Notebook, pk=pk)
        serializer = NotebookSerializer(note).data
        info = {
            'status': 'Note taken successfully',
            'note': serializer
        }
        return Response(info, status=status.HTTP_200_OK)

    def delete(self,request,pk):
        try:
            notebook = Notebook.objects.get(pk=pk)
            notebook.delete()
            return Response({'status : This note deleted successfully'})
        except:
            return Response({'status : Cannot find this note'})

    def put(self, request, pk):
        note = get_object_or_404(Notebook, pk=pk)
        serializer = NotebookSerializer(note, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def patch(self, request, pk):
        note = get_object_or_404(Notebook, pk=pk)
        serializer = NotebookSerializer(note, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)