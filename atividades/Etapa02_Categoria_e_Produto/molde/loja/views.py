from django.views.generic import TemplateView


# ---------------------------------------------------------------- início
class HomeView(TemplateView):
    template_name = "home.html"
