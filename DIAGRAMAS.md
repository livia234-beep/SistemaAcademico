# Diagramas do Sistema Acadêmico

## Caso de uso (PlantUML)
```plantuml
@startuml
left to right direction
actor Administrador
rectangle "Sistema Acadêmico" {
 usecase "Gerenciar pessoas" as A
 usecase "Gerenciar ocupações" as B
 usecase "Gerenciar instituições" as C
 usecase "Gerenciar áreas do saber" as D
 usecase "Gerenciar cursos" as E
 usecase "Gerenciar turnos" as F
 usecase "Gerenciar disciplinas" as G
 usecase "Gerenciar matrículas" as H
 usecase "Gerenciar avaliações" as I
 usecase "Gerenciar frequência" as J
 usecase "Gerenciar turmas" as K
 usecase "Gerenciar cidades e UFs" as L
 usecase "Gerenciar ocorrências" as M
 usecase "Associar disciplinas aos cursos" as N
 usecase "Gerenciar tipos de avaliação" as O
 usecase "Consultar listagens" as P
}
Administrador --> A
Administrador --> B
Administrador --> C
Administrador --> D
Administrador --> E
Administrador --> F
Administrador --> G
Administrador --> H
Administrador --> I
Administrador --> J
Administrador --> K
Administrador --> L
Administrador --> M
Administrador --> N
Administrador --> O
Administrador --> P
@enduml
```

## Diagrama de classes (PlantUML)
```plantuml
@startuml
class UF
class Cidade
class Ocupacao
class Pessoa
class Estudante
class Servidor
class Instituicao
class AreaSaber
class Curso
class Turno
class Disciplina
class CursoDisciplina
class Matricula
class TipoAvaliacao
class Avaliacao
class NotaAvaliacao
class Frequencia
class Turma
class TurmaEstudante
class Ocorrencia
class EstudanteDisciplina
Pessoa <|-- Estudante
Pessoa <|-- Servidor
UF "1" -- "*" Cidade
Ocupacao "1" -- "*" Pessoa
Cidade "1" -- "*" Pessoa
Cidade "1" -- "*" Instituicao
AreaSaber "1" -- "*" Curso
AreaSaber "1" -- "*" Disciplina
Instituicao "1" -- "*" Curso
Curso "1" -- "*" CursoDisciplina
Disciplina "1" -- "*" CursoDisciplina
Turno "1" -- "*" CursoDisciplina
Instituicao "1" -- "*" Matricula
Curso "1" -- "*" Matricula
Estudante "1" -- "*" Matricula
Curso "1" -- "*" Avaliacao
Disciplina "1" -- "*" Avaliacao
TipoAvaliacao "1" -- "*" Avaliacao
Estudante "1" -- "*" NotaAvaliacao
Avaliacao "1" -- "*" NotaAvaliacao
Curso "1" -- "*" Frequencia
Disciplina "1" -- "*" Frequencia
Estudante "1" -- "*" Frequencia
Turno "1" -- "*" Turma
Turma "1" -- "*" TurmaEstudante
Estudante "1" -- "*" TurmaEstudante
Pessoa "0..1" -- "*" Ocorrencia
Estudante "1" -- "*" EstudanteDisciplina
Disciplina "1" -- "*" EstudanteDisciplina
Curso "1" -- "*" EstudanteDisciplina
@enduml
```
