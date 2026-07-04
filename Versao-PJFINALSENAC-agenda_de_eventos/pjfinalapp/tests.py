from django.test import TestCase
from django.contrib.auth.models import User
from .models import Evento, Inscricao, Local, Categoria

class EventoModelTest(TestCase):

    def setUp(self):
        """Prepara os dados iniciais antes de rodar cada teste."""
        self.user = User.objects.create_user(username='MMLP', password='tresesquilos')
        
        self.local = Local.objects.create(nome='Auditório Principal', endereco='Rua dos Eventos, 123')

    def test_criar_evento_com_campos_do_front(self):
        """Garante que um evento é salvo corretamente usando os campos que vieram do front."""
        evento = Evento.objects.create(
            titulo='Workshop de Django',
            limite_participantes=50,
            categoria_texto='Tecnologia',
            modalidade='Presencial',
            organizador=self.user,
            local=self.local
        )
        
        self.assertEqual(Evento.objects.count(), 1)
        self.assertEqual(evento.titulo, 'Workshop de Django')
        self.assertEqual(evento.modalidade, 'Presencial')

    def test_str_representacao_do_modelo(self):
        """Verifica se a representação em texto do modelo retorna o título do evento."""
        evento = Evento.objects.create(
            titulo='Festa de Formatura',
            organizador=self.user
        )
        self.assertEqual(str(evento), 'Festa de Formatura')


class InscricaoModelTest(TestCase):

    def setUp(self):
        """Prepara dados para testar inscrições."""
        self.organizador = User.objects.create_user(username='organizador', password='123')
        self.participante = User.objects.create_user(username='participante_joao', password='123')
        self.evento = Evento.objects.create(titulo='Conferência Nacional', organizador=self.organizador)

    def test_criar_inscricao_com_sucesso(self):
        """Verifica se a inscrição de um usuário em um evento funciona."""
        inscricao = Inscricao.objects.create(
            evento=self.evento,
            usuario=self.participante,
            status='confirmada'
        )
        self.assertEqual(Inscricao.objects.count(), 1)
        self.assertEqual(inscricao.status, 'confirmada')

    def test_impedir_inscricao_duplicada(self):
        """Garante que a regra 'unique_together' impede o mesmo usuário de se inscrever duas vezes."""
        Inscricao.objects.create(evento=self.evento, usuario=self.participante)
        from django.db import IntegrityError
        with self.assertRaises(IntegrityError):
            Inscricao.objects.create(evento=self.evento, usuario=self.participante)