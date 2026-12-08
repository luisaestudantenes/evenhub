from django.conf import settings
from django.db import models


class Categoria(models.Model):
    nome = models.CharField(max_length=100, unique=True)
    descricao = models.TextField(blank=True)

    class Meta:
        ordering = ['nome']

    def __str__(self):
        return self.nome


class Evento(models.Model):
    titulo = models.CharField(max_length=200)
    descricao = models.TextField(blank=True)
    local = models.CharField(max_length=200)
    data_evento = models.DateTimeField()
    vagas = models.PositiveIntegerField(default=30)
    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='eventos',
    )

    class Meta:
        ordering = ['data_evento']

    def __str__(self):
        return self.titulo


class Inscricao(models.Model):
    STATUS_CHOICES = [
        ('CONFIRMADA', 'Confirmada'),
        ('PENDENTE', 'Pendente'),
        ('CANCELADA', 'Cancelada'),
    ]

    participante = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='inscricoes',
    )
    evento = models.ForeignKey(
        Evento,
        on_delete=models.CASCADE,
        related_name='inscricoes',
    )
    status = models.CharField(max_length=12, choices=STATUS_CHOICES, default='CONFIRMADA')
    data_inscricao = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-data_inscricao']
        constraints = [
            models.UniqueConstraint(
                fields=['participante', 'evento'],
                name='inscricao_unica_por_usuario_evento',
            )
        ]

    def __str__(self):
        return f'{self.participante} - {self.evento}'