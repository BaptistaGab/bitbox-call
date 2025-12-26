from django.urls import path
from .views import DashboardTicketsView, CreateTicketView, CompanyListView

urlpatterns = [
    path('dashboard/tickets/', DashboardTicketsView.as_view()),
    path('tickets/create/', CreateTicketView.as_view()),
    path("companies/", CompanyListView.as_view()),
]
