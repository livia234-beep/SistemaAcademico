
from django.contrib import admin
from .models import (
    UF, Cidade, Ocupacao, Pessoa, Estudante, Servidor, Instituicao,
    AreaSaber, Curso, Turno, Disciplina, CursoDisciplina, Matricula,
    TipoAvaliacao, Avaliacao, NotaAvaliacao, Frequencia, Turma,
    TurmaEstudante, Ocorrencia, EstudanteDisciplina
)


class PessoaInline(admin.TabularInline):
    model = Pessoa
    extra = 1


class CursoInstituicaoInline(admin.TabularInline):
    model = Curso
    fk_name = "instituicao"
    extra = 1


class CursoAreaInline(admin.TabularInline):
    model = Curso
    fk_name = "area_saber"
    extra = 1


class CursoDisciplinaInline(admin.TabularInline):
    model = CursoDisciplina
    extra = 1


class AvaliacaoInline(admin.TabularInline):
    model = Avaliacao
    extra = 1


class TurmaEstudanteInline(admin.TabularInline):
    model = TurmaEstudante
    extra = 1


class CidadeInline(admin.TabularInline):
    model = Cidade
    extra = 1


class EstudanteDisciplinaInline(admin.TabularInline):
    model = EstudanteDisciplina
    extra = 1


class NotaAvaliacaoInline(admin.TabularInline):
    model = NotaAvaliacao
    extra = 1


class FrequenciaInline(admin.TabularInline):
    model = Frequencia
    extra = 1


@admin.register(UF)
class UFAdmin(admin.ModelAdmin):
    list_display = ("nome", "sigla")
    inlines = [CidadeInline]


@admin.register(Cidade)
class CidadeAdmin(admin.ModelAdmin):
    list_display = ("nome", "uf")


@admin.register(Ocupacao)
class OcupacaoAdmin(admin.ModelAdmin):
    list_display = ("nome",)
    inlines = [PessoaInline]


@admin.register(Pessoa)
class PessoaAdmin(admin.ModelAdmin):
    list_display = ("nome", "cpf", "email", "cidade", "ocupacao")
    search_fields = ("nome", "cpf", "email")


@admin.register(Estudante)
class EstudanteAdmin(admin.ModelAdmin):
    list_display = ("nome", "matricula_academica", "cpf", "email")
    inlines = [
        EstudanteDisciplinaInline,
        NotaAvaliacaoInline,
        FrequenciaInline
    ]


@admin.register(Servidor)
class ServidorAdmin(admin.ModelAdmin):
    list_display = ("nome", "siape", "cpf", "email")


@admin.register(Instituicao)
class InstituicaoAdmin(admin.ModelAdmin):
    list_display = ("nome", "email", "telefone", "cidade")
    inlines = [CursoInstituicaoInline]


@admin.register(AreaSaber)
class AreaSaberAdmin(admin.ModelAdmin):
    list_display = ("nome",)
    inlines = [CursoAreaInline]


@admin.register(Curso)
class CursoAdmin(admin.ModelAdmin):
    list_display = (
        "nome", "carga_horaria_total", "duracao_meses",
        "area_saber", "instituicao"
    )
    inlines = [CursoDisciplinaInline]


@admin.register(Turno)
class TurnoAdmin(admin.ModelAdmin):
    list_display = ("nome",)


@admin.register(Disciplina)
class DisciplinaAdmin(admin.ModelAdmin):
    list_display = ("nome", "area_saber")
    inlines = [AvaliacaoInline]


@admin.register(Matricula)
class MatriculaAdmin(admin.ModelAdmin):
    list_display = (
        "pessoa", "instituicao", "curso",
        "data_inicio", "data_previsao_termino"
    )


@admin.register(TipoAvaliacao)
class TipoAvaliacaoAdmin(admin.ModelAdmin):
    list_display = ("nome",)


@admin.register(Avaliacao)
class AvaliacaoAdmin(admin.ModelAdmin):
    list_display = (
        "descricao", "curso", "disciplina", "nota", "tipoavaliacao"
    )


@admin.register(NotaAvaliacao)
class NotaAvaliacaoAdmin(admin.ModelAdmin):
    list_display = ("estudante", "avaliacao", "nota")


@admin.register(Frequencia)
class FrequenciaAdmin(admin.ModelAdmin):
    list_display = ("pessoa", "curso", "disciplina", "numero_faltas")


@admin.register(Turma)
class TurmaAdmin(admin.ModelAdmin):
    list_display = ("nome", "turno")
    inlines = [TurmaEstudanteInline]


@admin.register(Ocorrencia)
class OcorrenciaAdmin(admin.ModelAdmin):
    list_display = ("descricao", "data", "curso", "disciplina", "pessoa")


@admin.register(CursoDisciplina)
class CursoDisciplinaAdmin(admin.ModelAdmin):
    list_display = ("curso", "disciplina", "turno", "carga_horaria")


@admin.register(TurmaEstudante)
class TurmaEstudanteAdmin(admin.ModelAdmin):
    list_display = ("turma", "estudante")


@admin.register(EstudanteDisciplina)
class EstudanteDisciplinaAdmin(admin.ModelAdmin):
    list_display = ("estudante", "disciplina", "curso")
