from django.views.generic import ListView
from studentorg.models import Organization

class OrganizationList(ListView):
    model = Organization
    template_name = "organization_list.html"
    context_object_name = "organizations"
