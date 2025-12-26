from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated

from .models import Ticket, Company
from .serializers import (
    TicketSerializer,
    TicketCreateSerializer,
    CompanySerializer
)


class DashboardTicketsView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user
    
        if user.is_superuser:
            tickets = Ticket.objects.all().order_by('-created_at')[:5]
        else:
            tickets = Ticket.objects.filter(
                company=user.profile.company
            ).order_by('-created_at')[:5]
    
        serializer = TicketSerializer(tickets, many=True)
        return Response(serializer.data)


class CreateTicketView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = TicketCreateSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save(
                created_by=request.user,
                company=request.user.profile.company
            )

            return Response(
                {"message": "Ticket criado com sucesso"},
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


# ⚠️ Use apenas para ADMIN ou telas internas
class CompanyListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        companies = Company.objects.all()
        serializer = CompanySerializer(companies, many=True)
        return Response(serializer.data)
