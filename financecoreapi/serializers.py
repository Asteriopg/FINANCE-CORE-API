from rest_framework import serializers
from .models import Ativo, Investimento

class AtivoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ativo
        fields = '__all__'
        read_only_fields = ['usuario']
        
        
class InvestimentoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Investimento
        fields = '__all__'       
        read_only_fields = ['usuario', 'data_compra']
        