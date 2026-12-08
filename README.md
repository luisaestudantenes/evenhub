# EventHub

Aplicação web de gestão e inscrição em eventos desenvolvida em **Python** e **Django** (arquitetura **MTV**), com interface responsiva em **Bootstrap 5** e banco de dados **SQLite**.

## Funcionalidades

- **Autenticação de usuários:** Cadastro, login e logout de usuários com proteção de rotas.
- **Gestão de eventos (CRUD):** Criação, visualização, edição e exclusão de eventos, com controle de vagas/capacidade e informações do evento.
- **Inscrições em eventos:** Permite que usuários autenticados realizem e gerenciem suas inscrições nos eventos disponíveis.
- **Interface responsiva:** Páginas estilizadas com Bootstrap 5 para uso em computadores e dispositivos móveis.

## Tecnologias utilizadas

- **Linguagem:** Python 3
- **Framework web:** Django
- **Banco de dados:** SQLite
- **Front-end:** HTML5, CSS3 e Bootstrap 5
- **Controle de versão:** Git e GitHub

## Arquitetura do projeto

O sistema segue o padrão **MTV (Model-Template-View)** do Django:

- **Models (`eventos/models.py`):** Definem as entidades e tabelas do banco de dados (usuários, eventos e inscrições), além dos relacionamentos e regras de negócio.
- **Templates (`eventos/templates/`):** Camada de apresentação em HTML5, CSS3 e Bootstrap 5 responsável por renderizar as telas do sistema.
- **Views (`eventos/views.py`) e URLs (`core/urls.py`, `eventos/urls.py`):** Recebem as requisições HTTP, aplicam permissões de acesso e validações, executam operações CRUD e retornam as respostas ao usuário.

## Modelo Entidade-Relacionamento (ER)

```mermaid
erDiagram
    USER ||--o{ EVENTO : "organiza (organizador)"
    USER ||--o{ INSCRICAO : "realiza (participante)"
    EVENTO ||--o{ INSCRICAO : "recebe"

    USER {
        int id PK
        string username
        string email
        string password
    }
    EVENTO {
        int id PK
        string titulo
        text descricao
        datetime data_inicio
        string local
        int capacidade_maxima
        int organizador_id FK
    }
    INSCRICAO {
        int id PK
        int usuario_id FK
        int evento_id FK
        datetime data_inscricao
    }