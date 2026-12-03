# DrawningHall-Projeto-PPI-PDS
Membros: **Haniel Silva de Oliveira**, **Larissa de Fátima Silva**, **Yasmin Carla Gomes de Moura Oliveira** 

Aplicação web interativa para criação e compartilhamento de desenhos digitais em um mural comunitário, desenvolvida como projeto integrador das disciplinas de **Programação para Internet (PPI)** e **Projeto de Desenvolvimento de Software (PDS)**.

* **Aplicação na Nuvem (Vercel):** `https://drawning-hall-projeto-ppi-pds.vercel.app/`
* **Repositório e Quadro Kanban (GitHub / GitHub Projects):** `https://github.com/users/haniel-silva/projects/1`

---

---

## Funcionalidades

<<<<<<< Updated upstream
* **Autenticação, Perfil e Controle de Acesso**
  * Cadastro e login de usuários com gerenciamento de sessão via Flask.
  * Armazenamento seguro de senhas com hash (`generate_password_hash` e `check_password_hash` do `werkzeug.security`).
  * Definição e atualização de foto de perfil em Base64.
  * Proteção de rotas restritas a usuários autenticados.
* **Configuração e Estúdio de Desenho (`p5.js`)**
  * Definição personalizada de largura e altura do canvas antes de iniciar o desenho.
  * Ferramenta de **pincel** com seleção de cor e ajuste de espessura.
  * Ferramenta de **balde de tinta** (*flood fill*) para preenchimento de áreas.
  * Botão de **limpar todo o desenho** com confirmação e proteção para não disparar durante a interação com o modal de publicação.
  * Ferramentea de **color picker** para pegar cores desenhadas na tela
  * Exportação da arte em PNG (Base64) para publicação no mural.
* **Mural Público e Interação Social**
  * Exibição pública dos desenhos em ordem cronológica inversa (mais recentes primeiro) com título, autor e foto de perfil.
  * Exclusão de desenhos pertencentes ao usuário autenticado.
  * Sistema de seguidores entre usuários.
=======
- **Autenticação, Perfil e Controle de Acesso**
  - Cadastro e login de usuários com gerenciamento de sessão via Flask.
  - Armazenamento seguro de senhas com hash (`generate_password_hash` e `check_password_hash` do `werkzeug.security`).
  - Definição e atualização de foto de perfil em Base64.
  - Proteção de rotas restritas a usuários autenticados (como `/meu-mural`, `/setup`, `/desenho` e `/salvar-mural`).
- **Configuração e Frontend de Desenho (`p5.js`)**
  - Definição personalizada de largura e altura do canvas antes de iniciar o desenho.
  - Ferramenta de **pincel** com seleção de cor e ajuste de espessura, além de **borracha** e **desfazer** (`Ctrl+Z`).
  - Ferramenta de **balde de tinta** (*flood fill*) para preenchimento de áreas.
  - Ferramenta de **color picker** (conta-gotas) para capturar cores diretamente na tela.
  - Botão de **limpar todo o desenho** com confirmação e proteção para não disparar durante a interação com o modal de publicação.
  - Exportação da arte em PNG (Base64) para publicação no mural.
- **Mural Público, Meu Mural e Interação Social**
  - Exibição pública dos desenhos em ordem cronológica inversa (mais recentes primeiro) com título, autor e foto de perfil, além de filtro entre **Todos** e **Seguindo**.
  - Área `/meu-mural` com os desenhos do usuário autenticado e listas de seguidores e seguindo.
  - **Importação de imagens** do computador diretamente para o mural pessoal e **exportação (download em PNG)** de qualquer desenho publicado.
  - Curtidas, comentários e exclusão de comentários (pelo autor do comentário ou dono do desenho).
  - Exclusão de desenhos pertencentes ao usuário autenticado.
  - Sistema de seguidores entre usuários.
>>>>>>> Stashed changes

---

## Tecnologias Utilizadas

* **Backend:** Python, Flask, Flask-SQLAlchemy, Flask-Migrate, Werkzeug
* **Frontend:** HTML5, Jinja2, CSS3, Bootstrap 5, JavaScript, **p5.js**, Font Awesome
* **Banco de Dados:** PostgreSQL (**Supabase**)
* **Versionamento, Gestão e Deploy:** Git, GitHub Desktop, GitHub, GitHub Projects, **Vercel**

---

## Estrutura do Projeto

DrawningHall/
├── app.py                  # Rotas e regras de negócio da aplicação Flask
├── models.py               # Modelos do banco de dados (Usuario, Desenho, Seguidor)
├── config.py               # Configurações da aplicação e conexão com o banco
├── templates/
<<<<<<< Updated upstream
│   ├── mural.html          # Mural de desenhos, autenticação, perfil e seguidores
│   ├── setup.html          # Configuração das dimensões do canvas
│   └── desenho.html        # Estúdio de desenho com p5.js e modal de publicação
│   └── index.html          # Página de cadastro/login
=======
│   ├── index.html          # Página inicial / acesso da aplicação
│   ├── mural.html          # Mural público, autenticação, perfil e interações sociais
│   ├── meu_mural.html      # Painel pessoal, importação/exportação de desenhos e conexões
│   ├── setup.html          # Configuração das dimensões do canvas
│   └── desenho.html        # Frontend de desenho com p5.js e modal de publicação
├── tests/
│   ├── __init__.py
│   └── test_sistema.py     # Testes automatizados do sistema com pytest
>>>>>>> Stashed changes
└── README.md

## Como rodar o projeto

## Opção 1: Flask Run

1. **Clone o repositório**

git clone https://github.com/haniel-silva/DrawningHall-Projeto-PPI-PDS
cd DrawningHall-Projeto-PPI-PDS

2. **Crie e ative o ambiente virtual**

python -m venv venv
# Windows:
venv\Scripts\activate
# Linux/macOS:
source venv/bin/activate

3. **Instale as dependências**

pip install -r requirements.txt

4. **Execute a aplicação**

flask run

4. **Configure as variáveis de ambiente:**

   Crie um arquivo `.env` na raiz do projeto com as variáveis abaixo (usando as credenciais configuradas no ambiente/banco):

   ```env
   CURRENT_DATABASE=postgresql
   DB_PASSWORD=sua-senha-do-banco
   DB_USERNAME=postgres.seu-usuario-supabase
   DB_HOST=aws-0-us-west-2.pooler.supabase.com
   DB_PORT=6543
   DB_NAME=postgres
   SECRET_KEY=sua-chave-secreta

## Opção 2: Vercel

Acesse o link público do Vercel (https://drawning-hall-projeto-ppi-pds.vercel.app/)