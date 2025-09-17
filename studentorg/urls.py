from django.urls import path
from .views import OrganizationList, OrganizationDetail

urlpatterns = [
    path("organizations/", OrganizationList.as_view(), name="org_list"),
    path("organizations/<int:pk>/", OrganizationDetail.as_view(), name="org_detail"),
]
