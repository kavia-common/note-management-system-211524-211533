from typing import Optional

from django.db.models import Q
from rest_framework import generics, status
from rest_framework.decorators import api_view
from rest_framework.pagination import PageNumberPagination
from rest_framework.response import Response

from .models import Note
from .serializers import NoteSerializer


class TenPerPagePagination(PageNumberPagination):
    """
    Pagination class for listing results with a default page size of 10.
    Clients can set ?page= and optionally ?page_size= but capped to MAX_PAGE_SIZE.
    """
    page_size = 10
    page_size_query_param = "page_size"
    max_page_size = 100


# PUBLIC_INTERFACE
class NoteListCreateView(generics.ListCreateAPIView):
    """List notes with pagination and simple search, or create a new note.

    Query params:
    - q: optional substring to search within title or content
    - page, page_size: standard pagination params
    Notes are ordered by most recently updated by default.
    """
    serializer_class = NoteSerializer
    pagination_class = TenPerPagePagination

    def get_queryset(self):
        qs = Note.objects.all().order_by("-updated_at")
        q: Optional[str] = self.request.query_params.get("q")
        if q:
            qs = qs.filter(Q(title__icontains=q) | Q(content__icontains=q))
        return qs


# PUBLIC_INTERFACE
class NoteRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    """Retrieve, update (PUT/PATCH), or delete a note by id."""
    queryset = Note.objects.all()
    serializer_class = NoteSerializer
    lookup_field = "pk"


@api_view(["GET"])
def health(request):
    """Simple health check endpoint used by tests and monitoring."""
    return Response({"message": "Server is up!"}, status=status.HTTP_200_OK)
