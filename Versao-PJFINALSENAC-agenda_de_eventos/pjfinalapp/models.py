from django.db import models
from django.contrib.auth.models import User

class Local(models.Model):
    """Armazena as informações de onde o evento vai acontecer."""
    nome = models.CharField(max_length=150)
    endereco = models.CharField(max_length=255, blank=True, null=True)
    capacidade = models.PositiveIntegerField(help_text="Capacidade máxima de pessoas", blank=True, null=True)

    def __str__(self):
        return self.nome

class Categoria(models.Model):
    """Classifica os tipos de eventos (ex: Palestra, Show, Workshop)."""
    nome = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.nome

class Evento(models.Model):
    """Modelo principal baseado nos inputs exatos do formulário do Front."""
    
    titulo = models.CharField(max_length=200, help_text="Nome do Evento (name='nome_evento')")
    limite_participantes = models.PositiveIntegerField(help_text="Quantos Participantes? (name='participantes')", blank=True, null=True)
    categoria_texto = models.CharField(max_length=100, help_text="Tipo de Evento (name='tipo_evento')", blank=True, null=True)
    modalidade = models.CharField(max_length=100, help_text="Presencial, Remoto ou Híbrido? (name='modalidade')", blank=True, null=True)
    
    descricao = models.TextField(blank=True, null=True)
    data_inicio = models.DateTimeField(blank=True, null=True)
    data_fim = models.DateTimeField(blank=True, null=True)
    organizador = models.ForeignKey(User, on_delete=models.CASCADE, related_name='eventos_criados')
    local = models.ForeignKey(Local, on_delete=models.SET_NULL, null=True, blank=True)
    categoria = models.ForeignKey(Categoria, on_delete=models.PROTECT, related_name='eventos', null=True, blank=True)
    
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-criado_em']

    def __str__(self):
        return self.titulo

class Inscricao(models.Model):
    """Gerencia quais usuários se inscreveram nos eventos."""
    evento = models.ForeignKey(Evento, on_delete=models.CASCADE, related_name='inscricoes')
    usuario = models.ForeignKey(User, on_delete=models.CASCADE, related_name='minhas_inscricoes')
    data_inscricao = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, default='confirmada')

    class Meta:
        unique_together = ('evento', 'usuario')

    def __str__(self):
        return f"{self.usuario.username} - {self.evento.titulo}"