from django.db import models
from django.contrib.auth.models import User

class Ativo(models.Model):
    TIPO_ATIVO_CHOICES = (
        ('ACAO', 'Ação'),
        ('CRIPTO', 'Criptomoeda'),
        ('FII', 'Fundo Imobiliário'),
    )
    
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    nome = models.CharField(max_length=200)
    ticker = models.CharField(max_length=20)
    tipo_ativo = models.CharField(max_length=20, choices=TIPO_ATIVO_CHOICES)

    def __str__(self):
        return self.ticker


class Investimento(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    ativo = models.ForeignKey(Ativo, on_delete=models.CASCADE)
    quantidade = models.FloatField()
    preco_compra = models.FloatField()
    data_compra = models.DateField(auto_now_add=True)

    def valor_investido(self):
        return self.quantidade * self.preco_compra
    