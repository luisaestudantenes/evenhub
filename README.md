# EventHub

Aplicação web de gestão e inscrição em eventos desenvolvida em **Python** e **Django** (arquitetura MTV), utilizando **SQLite** e **Bootstrap 5**.

## Funcionalidades Implementadas

* **Autenticação de usuários:** Cadastro, login e logout (`django.contrib.auth`).
* **Listagem e busca de eventos:** Visualização de eventos ordenados por data com filtro por título.
* **CRUD de eventos:** Criação, visualização de detalhes, edição e exclusão de eventos para usuários autenticados.
* **Sistema de inscrições:** Inscrição e cancelamento em eventos com controle de vagas disponíveis, prevenção de inscrições duplicadas e histórico de status (`CONFIRMADA` / `CANCELADA`).
* **Área do participante:** Página **Minhas Inscrições** listando todos os eventos em que o usuário está inscrito.
* **Painel administrativo:** Gerenciamento de categorias, eventos, inscrições e usuários via `/admin/`.

## Tecnologias Utilizadas

* Python 3
* Django
* SQLite
* HTML5, CSS3 e Bootstrap 5

## Como Executar o Projeto Localmente

1. **Clone o repositório:**
   ```bash
   git clone <URL_DO_SEU_REPOSITORIO>
   cd evenhub