import os
import sys
import pytest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
os.environ["CURRENT_DATABASE"] = "sqlite"
os.environ["SQLITE_DATABASE_PATH"] = ":memory:"
os.environ["SECRET_KEY"] = "chave-teste-pytest"

from app import app, db
from models import Usuario, Desenho, Seguidor, Curtida, Comentario

@pytest.fixture
def client():
    app.config["TESTING"] = True
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
    app.config["SECRET_KEY"] = "chave-teste-pytest"

    with app.app_context():
        db.create_all()
        with app.test_client() as test_client:
            yield test_client
        db.session.remove()
        db.drop_all()


def cadastrar_e_logar(client, nome="artista1", senha="123"):
    return client.post(
        "/login",
        data={"acao": "cadastrar", "usuario": nome, "senha": senha},
        follow_redirects=True,
    )


def criar_desenho_helper(client, titulo="Quadro Teste", imagem="data:image/png;base64,iVBORw0KGgo="):
    return client.post(
        "/salvar-mural",
        data={"titulo_desenho": titulo, "imagem_base64": imagem},
        follow_redirects=True,
    )


# 1. Acesso inicial e autenticação (Usuario)

def test_01_acesso_mural_inicial(client):
    resp = client.get("/")
    assert resp.status_code == 200


def test_02_cadastro_usuario_e_persistencia(client):
    resp = cadastrar_e_logar(client, nome="haniel_test", senha="senha_segura")
    assert resp.status_code == 200

    with app.app_context():
        usuario = Usuario.query.filter_by(nome="haniel_test").first()
        assert usuario is not None
        assert usuario.senha != "senha_segura"


def test_03_login_e_logout_fluxo_sessao(client):
    cadastrar_e_logar(client, nome="user_sessao", senha="123")
    client.get("/logout", follow_redirects=True)

    resp_login = client.post(
        "/login",
        data={"acao": "entrar", "usuario": "user_sessao", "senha": "123"},
        follow_redirects=True,
    )
    assert resp_login.status_code == 200
    assert "user_sessao".encode("utf-8") in resp_login.data


def test_04_login_invalido_e_bloqueio_rota_privada(client):
    resp_invalido = client.post(
        "/login",
        data={"acao": "entrar", "usuario": "inexistente", "senha": "errada"},
    )
    assert resp_invalido.status_code == 200
    assert "Usuário ou senha incorretos!".encode("utf-8") in resp_invalido.data

    resp_meu_mural = client.get("/meu-mural", follow_redirects=False)
    assert resp_meu_mural.status_code in (301, 302)


# 2. Criação, listagem e exclusão de desenhos (Desenho)

def test_05_fluxo_setup_e_canvas_desenho_autenticado(client):
    cadastrar_e_logar(client, nome="pintor1", senha="123")

    resp_setup = client.get("/setup")
    assert resp_setup.status_code == 200

    resp_canvas = client.post(
        "/desenho",
        data={"altura-escolher": "500", "largura-escolher": "700"},
    )
    assert resp_canvas.status_code == 200


def test_06_salvar_desenho_no_mural_e_persistir(client):
    cadastrar_e_logar(client, nome="pintor2", senha="123")
    resp = criar_desenho_helper(client, titulo="Paisagem Noturna")
    assert resp.status_code == 200

    with app.app_context():
        desenho = Desenho.query.filter_by(titulo="Paisagem Noturna", autor="pintor2").first()
        assert desenho is not None

    resp_mural = client.get("/mural")
    assert "Paisagem Noturna".encode("utf-8") in resp_mural.data


def test_07_salvar_desenho_sem_imagem_nao_cria_registro(client):
    cadastrar_e_logar(client, nome="pintor3", senha="123")
    resp = client.post(
        "/salvar-mural",
        data={"titulo_desenho": "Sem Imagem", "imagem_base64": ""},
        follow_redirects=True,
    )
    assert resp.status_code == 200

    with app.app_context():
        assert Desenho.query.filter_by(titulo="Sem Imagem").first() is None


def test_08_excluir_proprio_desenho_remove_do_banco(client):
    cadastrar_e_logar(client, nome="autor_dono", senha="123")
    criar_desenho_helper(client, titulo="Para Apagar")

    with app.app_context():
        desenho = Desenho.query.filter_by(titulo="Para Apagar").first()
        assert desenho is not None
        desenho_id = desenho.id

    resp_del = client.post(f"/excluir/{desenho_id}", follow_redirects=True)
    assert resp_del.status_code == 200

    with app.app_context():
        assert Desenho.query.get(desenho_id) is None


# 3. Interações sociais (Curtida, Comentario, Seguidor)

def test_09_curtir_e_descurtir_desenho(client):
    cadastrar_e_logar(client, nome="curtidor", senha="123")
    criar_desenho_helper(client, titulo="Arte Curtida")

    with app.app_context():
        desenho_id = Desenho.query.filter_by(titulo="Arte Curtida").first().id

    resp_curtir = client.post(f"/curtir/{desenho_id}")
    assert resp_curtir.status_code == 200
    data_curtir = resp_curtir.get_json()
    assert data_curtir["sucesso"] is True
    assert data_curtir["curtiu"] is True
    assert data_curtir["total"] == 1

    resp_descurtir = client.post(f"/curtir/{desenho_id}")
    assert resp_descurtir.status_code == 200
    data_descurtir = resp_descurtir.get_json()
    assert data_descurtir["sucesso"] is True
    assert data_descurtir["curtiu"] is False
    assert data_descurtir["total"] == 0


def test_10_curtir_sem_login_retorna_401(client):
    with app.app_context():
        d = Desenho(titulo="Publico", autor="alguem", imagem="data:image/png;base64,abc")
        db.session.add(d)
        db.session.commit()
        d_id = d.id

    resp = client.post(f"/curtir/{d_id}")
    assert resp.status_code == 401
    assert resp.get_json()["sucesso"] is False


def test_11_comentar_desenho_e_persistir(client):
    cadastrar_e_logar(client, nome="comentarista", senha="123")
    criar_desenho_helper(client, titulo="Arte Comentada")

    with app.app_context():
        desenho_id = Desenho.query.filter_by(titulo="Arte Comentada").first().id

    resp = client.post(
        f"/comentar/{desenho_id}",
        json={"texto": "Muito bom esse traço!"},
    )
    assert resp.status_code == 200
    payload = resp.get_json()
    assert payload["sucesso"] is True
    assert payload["comentario"]["texto"] == "Muito bom esse traço!"

    with app.app_context():
        comentario_db = Comentario.query.filter_by(desenho_id=desenho_id).first()
        assert comentario_db is not None
        assert comentario_db.usuario == "comentarista"


def test_12_excluir_comentario_proprio(client):
    cadastrar_e_logar(client, nome="user_cmt", senha="123")
    criar_desenho_helper(client, titulo="Arte Com Comentario")

    with app.app_context():
        desenho_id = Desenho.query.filter_by(titulo="Arte Com Comentario").first().id

    resp_add = client.post(f"/comentar/{desenho_id}", json={"texto": "Comentario temporario"})
    comentario_id = resp_add.get_json()["comentario"]["id"]

    resp_del = client.post(f"/excluir-comentario/{comentario_id}")
    assert resp_del.status_code == 200
    assert resp_del.get_json()["sucesso"] is True

    with app.app_context():
        assert Comentario.query.get(comentario_id) is None


def test_13_seguir_e_deixar_de_seguir_usuario(client):
    cadastrar_e_logar(client, nome="alvo_artista", senha="123")
    client.get("/logout")
    cadastrar_e_logar(client, nome="fa_artista", senha="123")

    resp_seguir = client.post("/seguir/alvo_artista")
    assert resp_seguir.status_code == 200
    assert resp_seguir.get_json()["seguindo"] is True

    with app.app_context():
        assert Seguidor.query.filter_by(seguidor="fa_artista", seguido="alvo_artista").first() is not None

    resp_unfollow = client.post("/seguir/alvo_artista")
    assert resp_unfollow.status_code == 200
    assert resp_unfollow.get_json()["seguindo"] is False


# 4. Fluxos integrados e regras de borda

def test_14_fluxo_completo_e_meu_mural(client):
    cadastrar_e_logar(client, nome="criador_full", senha="123")
    criar_desenho_helper(client, titulo="Obra Final")

    with app.app_context():
        desenho_id = Desenho.query.filter_by(titulo="Obra Final").first().id

    client.post(f"/curtir/{desenho_id}")
    client.post(f"/comentar/{desenho_id}", json={"texto": "Destaque do mural"})

    resp_meu_mural = client.get("/meu-mural")
    assert resp_meu_mural.status_code == 200
    assert "Obra Final".encode("utf-8") in resp_meu_mural.data


def test_15_nao_pode_seguir_a_si_mesmo(client):
    cadastrar_e_logar(client, nome="solitario", senha="123")
    resp = client.post("/seguir/solitario")
    assert resp.status_code == 400
    assert resp.get_json()["sucesso"] is False


def test_16_comentario_vazio_retorna_400(client):
    cadastrar_e_logar(client, nome="validador", senha="123")
    criar_desenho_helper(client, titulo="Desenho Validacao")

    with app.app_context():
        desenho_id = Desenho.query.filter_by(titulo="Desenho Validacao").first().id

    resp = client.post(f"/comentar/{desenho_id}", json={"texto": "   "})
    assert resp.status_code == 400
    assert resp.get_json()["sucesso"] is False