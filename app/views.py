from django.views import View
from django.shortcuts import render
from .models import (
    UF, Cidade, Ocupacao, Pessoa, Estudante, Servidor, Instituicao,
    AreaSaber, Curso, Turno, Disciplina, CursoDisciplina, Matricula,
    TipoAvaliacao, Avaliacao, NotaAvaliacao, Frequencia, Turma,
    TurmaEstudante, Ocorrencia, EstudanteDisciplina
)

class IndexView(View):
    def get(self, request):
        funcionalidades = [
            ("Pessoas", "pessoas"), ("Ocupações", "ocupacoes"),
            ("Instituições", "instituicoes"), ("Áreas do saber", "areas"),
            ("Cursos", "cursos"), ("Turnos", "turnos"),
            ("Disciplinas", "disciplinas"), ("Matrículas", "matriculas"),
            ("Avaliações", "avaliacoes"), ("Frequências", "frequencias"),
            ("Turmas", "turmas"), ("Cidades", "cidades"),
            ("Ocorrências", "ocorrencias"), ("Disciplinas por curso", "curso_disciplinas"),
            ("Tipos de avaliação", "tipos_avaliacao"), ("Notas", "notas"),
            ("Estudantes", "estudantes"), ("Servidores", "servidores"),
            ("Estados (UF)", "ufs"), ("Estudantes por turma", "turma_estudantes"),
            ("Estudantes por disciplina", "estudante_disciplinas"),
        ]
        return render(request, "index.html", {"funcionalidades": funcionalidades})

class ListaView(View):
    model = None
    titulo = ""

    def get(self, request):
        campos = list(self.model._meta.fields)
        registros = self.model.objects.all()
        linhas = [[getattr(obj, campo.name) for campo in campos] for obj in registros]
        return render(request, "lista.html", {
            "titulo": self.titulo, "campos": campos,
            "linhas": linhas, "total": registros.count()
        })

class PessoasView(ListaView): model, titulo = Pessoa, "Pessoas"
class OcupacoesView(ListaView): model, titulo = Ocupacao, "Ocupações"
class InstituicoesView(ListaView): model, titulo = Instituicao, "Instituições"
class AreasView(ListaView): model, titulo = AreaSaber, "Áreas do saber"
class CursosView(ListaView): model, titulo = Curso, "Cursos"
class TurnosView(ListaView): model, titulo = Turno, "Turnos"
class DisciplinasView(ListaView): model, titulo = Disciplina, "Disciplinas"
class MatriculasView(ListaView): model, titulo = Matricula, "Matrículas"
class AvaliacoesView(ListaView): model, titulo = Avaliacao, "Avaliações"
class FrequenciasView(ListaView): model, titulo = Frequencia, "Frequências"
class TurmasView(ListaView): model, titulo = Turma, "Turmas"
class CidadesView(ListaView): model, titulo = Cidade, "Cidades"
class OcorrenciasView(ListaView): model, titulo = Ocorrencia, "Ocorrências"
class CursoDisciplinasView(ListaView): model, titulo = CursoDisciplina, "Disciplinas por curso"
class TiposAvaliacaoView(ListaView): model, titulo = TipoAvaliacao, "Tipos de avaliação"
class NotasView(ListaView): model, titulo = NotaAvaliacao, "Notas das avaliações"
class EstudantesView(ListaView): model, titulo = Estudante, "Estudantes"
class ServidoresView(ListaView): model, titulo = Servidor, "Servidores"
class UFsView(ListaView): model, titulo = UF, "Estados (UF)"
class TurmaEstudantesView(ListaView): model, titulo = TurmaEstudante, "Estudantes por turma"
class EstudanteDisciplinasView(ListaView): model, titulo = EstudanteDisciplina, "Estudantes por disciplina"
