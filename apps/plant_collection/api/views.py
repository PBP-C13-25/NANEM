from django.shortcuts import get_object_or_404
from drf_spectacular.utils import OpenApiParameter, extend_schema, extend_schema_view
from rest_framework import generics, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.parsers import MultiPartParser, FormParser

from apps.core.schema import error_responses

from ..models import PlantCollection
from .serializers import LikeResponseSerializer, PlantCollectionSerializer

TAGS = ["Koleksi"]

# Format error ({"errors": ...} / {"detail": ...}) diatur handler global:
# apps.core.exceptions.api_exception_handler.

@extend_schema_view(
    get=extend_schema(
        tags=TAGS,
        summary="Daftar koleksi",
        parameters=[OpenApiParameter("owner", int, description="Id user pemilik (opsional).")],
    ),
    post=extend_schema(tags=TAGS, summary="Buat koleksi (multipart, foto maks 5 MB)"),
)
class CollectionListCreateAPIView(generics.ListCreateAPIView):
    serializer_class = PlantCollectionSerializer
    permission_classes = [IsAuthenticated]
    parser_classes = [MultiPartParser, FormParser]

    def get_queryset(self):
        queryset = (
            PlantCollection.objects
            .select_related("owner")
            .prefetch_related("likes")
            .order_by("-created_at")
        )
        
        owner_id = self.request.query_params.get("owner", "")
        if owner_id.isdigit():
            queryset = queryset.filter(owner_id=owner_id)
        return queryset

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

@extend_schema_view(
    get=extend_schema(tags=TAGS, summary="Detail koleksi"),
    put=extend_schema(tags=TAGS, summary="Ganti koleksi (pemilik)"),
    patch=extend_schema(tags=TAGS, summary="Ubah koleksi (pemilik)"),
    delete=extend_schema(tags=TAGS, summary="Hapus koleksi (pemilik)"),
)
class CollectionDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = PlantCollectionSerializer
    permission_classes = [IsAuthenticated]
    parser_classes = [MultiPartParser, FormParser]

    def get_queryset(self):
        queryset = (
            PlantCollection.objects
            .select_related("owner")
            .prefetch_related("likes")
        )
        if self.request.method in ("PUT", "PATCH", "DELETE"):
            queryset = queryset.filter(owner=self.request.user)
        return queryset

class ToggleLikeAPIView(APIView):
    permission_classes = [IsAuthenticated]

    @extend_schema(
        tags=TAGS,
        summary="Suka / batal suka koleksi",
        request=None,
        responses={200: LikeResponseSerializer, **error_responses(401, 404)},
    )
    def post(self, request, pk):
        post = get_object_or_404(PlantCollection, pk=pk)
        if post.likes.filter(pk=request.user.pk).exists():
            post.likes.remove(request.user)
            is_liked = False
        else:
            post.likes.add(request.user)
            is_liked = True

        return Response(
            {
                "is_liked": is_liked,
                "like_count": post.total_likes()
            },
            status=status.HTTP_200_OK
        )