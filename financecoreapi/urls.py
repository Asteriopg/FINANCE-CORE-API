from rest_framework.routers import DefaultRouter
from .views import AtivoViewSet, InvestimentoViewSet


router = DefaultRouter()
router.register(r'ativos', AtivoViewSet)
router.register(r'investimentos', InvestimentoViewSet)

urlpatterns = router.urls