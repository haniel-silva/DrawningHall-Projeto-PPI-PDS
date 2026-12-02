<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>DrawningHall - Mural</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/4.7.0/css/font-awesome.min.css">
    <style>
        body {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            color: #333;
        }
        .brand-badge {
            background: rgba(255, 255, 255, 0.95);
            color: #2d3748;
            border-radius: 999px;
            padding: 8px 16px;
            box-shadow: 0 6px 15px rgba(0,0,0,0.15);
            font-weight: 800;
            text-decoration: none;
            display: inline-flex;
            align-items: center;
            gap: 8px;
        }
        .brand-icon {
            color: #667eea;
        }
        .btn-custom {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            border: none;
            color: #fff;
        }
        .btn-custom:hover {
            opacity: 0.92;
            color: #fff;
        }
        .perfil-trigger {
            background: rgba(255, 255, 255, 0.95);
            color: #2d3748;
            border: none;
            border-radius: 999px;
            padding: 5px 14px 5px 6px;
            box-shadow: 0 6px 15px rgba(0,0,0,0.15);
            display: inline-flex;
            align-items: center;
            gap: 10px;
            font-weight: 700;
        }
        .perfil-trigger:hover {
            background: #ffffff;
            color: #2d3748;
        }
        .avatar-img {
            width: 34px;
            height: 34px;
            border-radius: 50%;
            object-fit: cover;
            border: 2px solid #667eea;
        }
        .avatar-fallback {
            width: 34px;
            height: 34px;
            border-radius: 50%;
            background: #eef2ff;
            color: #667eea;
            display: inline-flex;
            align-items: center;
            justify-content: center;
            font-size: 1rem;
        }
        .autor-avatar {
            width: 22px;
            height: 22px;
            border-radius: 50%;
            object-fit: cover;
            border: 1.5px solid #667eea;
            vertical-align: middle;
        }
        .comentario-avatar {
            width: 24px;
            height: 24px;
            border-radius: 50%;
            object-fit: cover;
            border: 1px solid #667eea;
            flex-shrink: 0;
        }
        .lista-comentarios {
            max-height: 180px;
            overflow-y: auto;
        }
        .comentario-item {
            background: #f8f9fa;
            border-radius: 8px;
            padding: 6px 10px;
            font-size: 0.85rem;
        }
        .card-desenho {
            background: #fff;
            border: none;
            border-radius: 12px;
            overflow: hidden;
            box-shadow: 0 6px 15px rgba(0,0,0,0.15);
        }
        .card-auth-modal {
            background: rgba(255, 255, 255, 0.98);
            border: none;
        }
    </style>
</head>
<body class="py-4" data-erro="{{ 'true' if erro else 'false' }}" data-aba="{{ aba_ativa or 'login' }}">

    <div class="container">
        <!-- Barra superior: Nome à esquerda | Conta/Perfil à direita -->
        <div class="d-flex justify-content-between align-items-center flex-wrap gap-3 mb-4">
            <a href="{{ url_for('index') }}" class="brand-badge">
                <i class="fa fa-paint-brush brand-icon"></i>
                <span>DrawningHall</span>
            </a>

            <div class="d-flex align-items-center gap-2">
                {% if usuario_atual %}
                    <a href="{{ url_for('definicao') }}" class="btn btn-light fw-semibold px-3 rounded-pill shadow-sm">
                        <i class="fa fa-plus me-1"></i> Novo Desenho
                    </a>

                    <div class="dropdown">
                        <button class="btn perfil-trigger dropdown-toggle" type="button" id="menuPerfil" data-bs-toggle="dropdown" aria-expanded="false" title="Abrir menu do perfil">
                            {% if foto_perfil %}
                                <img src="{{ foto_perfil }}" alt="Foto de {{ usuario_atual }}" class="avatar-img">
                            {% else %}
                                <span class="avatar-fallback">
                                    <i class="fa fa-user"></i>
                                </span>
                            {% endif %}
                            <span>{{ usuario_atual }}</span>
                        </button>
                        <ul class="dropdown-menu dropdown-menu-end shadow border-0 rounded-4 mt-2 p-2" aria-labelledby="menuPerfil">
                            <li>
                                <a class="dropdown-item rounded-3 fw-semibold py-2" href="{{ url_for('meu_mural') }}">
                                    <i class="fa fa-th-large me-2 text-primary"></i> Ver mural pessoal
                                </a>
                            </li>
                            <li>
                                <button type="button" class="dropdown-item rounded-3 py-2" data-bs-toggle="modal" data-bs-target="#modalFotoPerfil">
                                    <i class="fa fa-camera me-2 text-secondary"></i> Alterar foto de perfil
                                </button>
                            </li>
                            <li><hr class="dropdown-divider"></li>
                            <li>
                                <a class="dropdown-item rounded-3 text-danger py-2" href="{{ url_for('logout') }}">
                                    <i class="fa fa-sign-out me-2"></i> Sair
                                </a>
                            </li>
                        </ul>
                    </div>
                {% else %}
                    <button type="button" class="btn btn-light fw-semibold px-3 rounded-pill shadow-sm" onclick="abrirModalConta('login')">
                        <i class="fa fa-sign-in me-1"></i> Entrar
                    </button>
                    <button type="button" class="btn btn-outline-light fw-semibold px-3 rounded-pill" onclick="abrirModalConta('cadastro')">
                        <i class="fa fa-user-plus me-1"></i> Criar Conta
                    </button>
                {% endif %}
            </div>
        </div>

        {% if erro %}
        <div class="alert alert-danger shadow-sm rounded-3 mb-4" role="alert">
            <i class="fa fa-exclamation-circle me-1"></i> {{ erro }}
        </div>
        {% endif %}

        <!-- Filtro Todos vs Seguindo -->
        {% if usuario_atual %}
        <div class="mb-4 d-flex gap-2">
            <button type="button" class="btn btn-light btn-sm fw-bold px-3 rounded-pill shadow-sm" id="filtro-todos" onclick="filtrarMural('todos')">
                <i class="fa fa-globe me-1"></i> Todos
            </button>
            <button type="button" class="btn btn-outline-light btn-sm fw-bold px-3 rounded-pill" id="filtro-seguindo" onclick="filtrarMural('seguindo')">
                <i class="fa fa-users me-1"></i> Seguindo
            </button>
        </div>
        {% endif %}

        <!-- Mural Público -->
        {% if not desenhos %}
        <div class="text-center text-white py-5">
            <i class="fa fa-picture-o fa-3x mb-3 opacity-75"></i>
            <h3>O mural público ainda está vazio!</h3>
            <p class="text-white-50">Entre ou crie sua conta no canto superior para desenhar e publicar.</p>
        </div>
        {% else %}
        <div class="row row-cols-1 row-cols-md-3 g-4">
            {% for item in desenhos %}
            <div class="col item-mural" data-autor="{{ item.autor }}" data-seguindo="{{ 'true' if item.autor in seguindo else 'false' }}">
                <div class="card card-desenho h-100">
                    <img src="{{ item.imagem }}" class="card-img-top border-bottom" alt="Desenho de {{ item.autor }}">
                    <div class="card-body d-flex flex-column justify-content-between">
                        <div>
                            <h5 class="card-title fw-bold text-dark">{{ item.titulo }}</h5>
                            {% set foto_autor = fotos_autores.get(item.autor) if fotos_autores else None %}
                            
                            <div class="d-flex justify-content-between align-items-center mb-3 gap-2">
                                <p class="card-text text-muted small mb-0 d-flex align-items-center gap-2">
                                    {% if foto_autor %}
                                        <img src="{{ foto_autor }}" alt="Foto de {{ item.autor }}" class="autor-avatar">
                                    {% else %}
                                        <i class="fa fa-user-circle"></i>
                                    {% endif %}
                                    <strong>{{ item.autor }}</strong>
                                </p>

                                {% if usuario_atual and usuario_atual != item.autor %}
                                    {% set ja_segue = item.autor in seguindo %}
                                    <button type="button" 
                                            class="btn btn-sm rounded-pill px-3 {{ 'btn-primary' if ja_segue else 'btn-outline-primary' }} btn-seguir-{{ item.autor }}"
                                            onclick="alternarSeguir('{{ item.autor }}')">
                                        <i class="fa {{ 'fa-check' if ja_segue else 'fa-user-plus' }} me-1"></i>
                                        <span>{{ 'Seguindo' if ja_segue else 'Seguir' }}</span>
                                    </button>
                                {% endif %}
                            </div>
                        </div>

                        {% set qtd_curtidas = total_curtidas.get(item.id, 0) if total_curtidas else 0 %}
                        {% set ja_curtiu = item.id in curtidos_usuario if curtidos_usuario else False %}
                        {% set lista_comentarios = comentarios_por_desenho.get(item.id, []) if comentarios_por_desenho else [] %}

                        <div>
                            <div class="d-flex align-items-center justify-content-between gap-2 mt-auto pt-2 border-top">
                                <div class="d-flex align-items-center gap-2">
                                    <button type="button"
                                            id="btn-curtir-{{ item.id }}"
                                            class="btn btn-sm rounded-pill px-3 {{ 'btn-danger' if ja_curtiu else 'btn-outline-danger' }}"
                                            onclick="alternarCurtida('{{ item.id }}')"
                                            title="{{ 'Descurtir' if ja_curtiu else 'Curtir' }}">
                                        <i class="fa {{ 'fa-heart' if ja_curtiu else 'fa-heart-o' }} me-1"></i>
                                        <span id="contador-curtidas-{{ item.id }}">{{ qtd_curtidas }}</span>
                                    </button>

                                    <button type="button"
                                            class="btn btn-outline-primary btn-sm rounded-pill px-3"
                                            data-bs-toggle="collapse"
                                            data-bs-target="#comentarios-{{ item.id }}"
                                            aria-expanded="false"
                                            title="Ver comentários">
                                        <i class="fa fa-comment-o me-1"></i>
                                        <span id="contador-comentarios-{{ item.id }}">{{ lista_comentarios|length }}</span>
                                    </button>
                                </div>

                                {% if usuario_atual == item.autor %}
                                <form action="{{ url_for('excluir', id_desenho=item.id) }}" method="POST" class="m-0">
                                    <button type="submit" class="btn btn-outline-secondary btn-sm rounded-pill px-3" title="Excluir Desenho">
                                        <i class="fa fa-trash me-1"></i> Excluir
                                    </button>
                                </form>
                                {% endif %}
                            </div>

                            <!-- Seção Expansível de Comentários -->
                            <div class="collapse mt-3 pt-2 border-top" id="comentarios-{{ item.id }}">
                                <div class="lista-comentarios d-flex flex-column gap-2 mb-2" id="lista-comentarios-{{ item.id }}">
                                    {% if not lista_comentarios %}
                                        <p class="text-muted small mb-0 text-center py-2 sem-comentarios">Nenhum comentário ainda.</p>
                                    {% else %}
                                        {% for c in lista_comentarios %}
                                            {% set foto_c = fotos_autores.get(c.usuario) if fotos_autores else None %}
                                            <div class="comentario-item d-flex justify-content-between align-items-start gap-2" id="comentario-item-{{ c.id }}">
                                                <div class="d-flex align-items-start gap-2">
                                                    {% if foto_c %}
                                                        <img src="{{ foto_c }}" alt="{{ c.usuario }}" class="comentario-avatar mt-1">
                                                    {% else %}
                                                        <i class="fa fa-user-circle text-secondary mt-1" style="font-size: 1.3rem;"></i>
                                                    {% endif %}
                                                    <div>
                                                        <strong class="d-block text-dark" style="font-size: 0.8rem;">{{ c.usuario }}</strong>
                                                        <span class="text-secondary text-break">{{ c.texto }}</span>
                                                    </div>
                                                </div>
                                                {% if usuario_atual and (usuario_atual == c.usuario or usuario_atual == item.autor) %}
                                                    <button type="button" class="btn btn-link text-danger p-0 border-0" title="Excluir comentário" onclick="excluirComentario('{{ c.id }}')">
                                                        <i class="fa fa-times"></i>
                                                    </button>
                                                {% endif %}
                                            </div>
                                        {% endfor %}
                                    {% endif %}
                                </div>

                                {% if usuario_atual %}
                                    <form onsubmit="enviarComentario(event, '{{ item.id }}')" class="d-flex gap-1 mt-2">
                                        <input type="text"
                                               id="input-comentario-{{ item.id }}"
                                               class="form-control form-control-sm rounded-pill"
                                               placeholder="Escreva um comentário..."
                                               maxlength="300"
                                               required>
                                        <button type="submit" class="btn btn-custom btn-sm rounded-pill px-3" title="Enviar">
                                            <i class="fa fa-paper-plane"></i>
                                        </button>
                                    </form>
                                {% else %}
                                    <div class="text-center mt-2">
                                        <button type="button" class="btn btn-link btn-sm text-decoration-none p-0" onclick="abrirModalConta('login')">
                                            Entre para comentar
                                        </button>
                                    </div>
                                {% endif %}
                            </div>
                        </div>
                    </div>
                </div>
            </div>
            {% endfor %}
        </div>
        {% endif %}
    </div>

    <!-- Modal Entrar / Criar Conta -->
    <div class="modal fade" id="modalConta" tabindex="-1" aria-hidden="true">
        <div class="modal-dialog modal-dialog-centered">
            <div class="modal-content card-auth-modal shadow-lg rounded-4 p-2">
                <div class="modal-header border-0 pb-0">
                    <button type="button" class="btn-close" data-bs-dismiss="modal" aria-label="Fechar"></button>
                </div>
                <div class="modal-body pt-0 px-4 pb-4 text-center">
                    <div class="mb-3">
                        <span class="bg-light p-3 rounded-circle d-inline-block text-primary shadow-sm">
                            <i class="fa fa-paint-brush fa-2x"></i>
                        </span>
                    </div>
                    <h4 class="fw-bold mb-1 text-dark">DrawningHall</h4>
                    <p class="text-muted small mb-4">Entre ou crie sua conta para desenhar e postar no mural</p>

                    <ul class="nav nav-pills nav-fill mb-3" id="pills-tab" role="tablist">
                        <li class="nav-item" role="presentation">
                            <button class="nav-link active fw-semibold" id="login-tab" data-bs-toggle="pill" data-bs-target="#login" type="button" role="tab">Entrar</button>
                        </li>
                        <li class="nav-item" role="presentation">
                            <button class="nav-link fw-semibold" id="cadastro-tab" data-bs-toggle="pill" data-bs-target="#cadastro" type="button" role="tab">Criar Conta</button>
                        </li>
                    </ul>

                    <div class="tab-content text-start" id="pills-tabContent">
                        <div class="tab-pane fade show active" id="login" role="tabpanel">
                            <form action="{{ url_for('login') }}" method="POST">
                                <input type="hidden" name="acao" value="entrar">
                                <div class="mb-3">
                                    <label class="form-label small fw-semibold text-secondary">Usuário</label>
                                    <input type="text" name="usuario" class="form-control" required>
                                </div>
                                <div class="mb-3">
                                    <label class="form-label small fw-semibold text-secondary">Senha</label>
                                    <input type="password" name="senha" class="form-control" required>
                                </div>
                                <button type="submit" class="btn btn-custom w-100 fw-bold py-2 rounded-3">Acessar Plataforma</button>
                            </form>
                        </div>

                        <div class="tab-pane fade" id="cadastro" role="tabpanel">
                            <form action="{{ url_for('login') }}" method="POST" onsubmit="return prepararFotoCadastro(this)">
                                <input type="hidden" name="acao" value="cadastrar">
                                <input type="hidden" name="foto_perfil" id="cadastro-foto-base64">
                                <div class="mb-3">
                                    <label class="form-label small fw-semibold text-secondary">Escolha um Usuário</label>
                                    <input type="text" name="usuario" class="form-control" required>
                                </div>
                                <div class="mb-3">
                                    <label class="form-label small fw-semibold text-secondary">Escolha uma Senha</label>
                                    <input type="password" name="senha" class="form-control" required>
                                </div>
                                <div class="mb-3">
                                    <label class="form-label small fw-semibold text-secondary">Foto de Perfil (opcional)</label>
                                    <input type="file" id="input-foto-cadastro" accept="image/*" class="form-control form-control-sm">
                                </div>
                                <button type="submit" class="btn btn-custom w-100 fw-bold py-2 rounded-3">Cadastrar e Entrar</button>
                            </form>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <!-- Modal Alterar Foto de Perfil -->
    {% if usuario_atual %}
    <div class="modal fade" id="modalFotoPerfil" tabindex="-1" aria-hidden="true">
        <div class="modal-dialog modal-dialog-centered modal-sm">
            <div class="modal-content border-0 rounded-4 shadow-lg">
                <div class="modal-header border-0 pb-0">
                    <h6 class="modal-title fw-bold">Foto de Perfil</h6>
                    <button type="button" class="btn-close" data-bs-dismiss="modal" aria-label="Fechar"></button>
                </div>
                <form action="{{ url_for('atualizar_foto') }}" method="POST" onsubmit="return prepararFotoAtualizacao(this)">
                    <div class="modal-body text-center">
                        <input type="hidden" name="foto_perfil" id="atualizar-foto-base64">
                        <div class="mb-3">
                            {% if foto_perfil %}
                                <img id="preview-foto-atual" src="{{ foto_perfil }}" alt="Preview" style="width: 84px; height: 84px; border-radius: 50%; object-fit: cover; border: 3px solid #667eea;">
                            {% else %}
                                <img id="preview-foto-atual" src="" alt="Preview" style="width: 84px; height: 84px; border-radius: 50%; object-fit: cover; border: 3px solid #667eea; display: none;">
                            {% endif %}
                        </div>
                        <input type="file" id="input-foto-atualizar" accept="image/*" class="form-control form-control-sm" required>
                    </div>
                    <div class="modal-footer border-0 pt-0">
                        <button type="submit" class="btn btn-custom w-100 fw-bold rounded-3">Salvar Foto</button>
                    </div>
                </form>
            </div>
        </div>
    </div>
    {% endif %}

    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
    <script>
        function abrirModalConta(aba) {
            const tabEl = document.querySelector(aba === 'cadastro' ? '#cadastro-tab' : '#login-tab');
            if (tabEl) {
                bootstrap.Tab.getOrCreateInstance(tabEl).show();
            }
            const modalEl = document.getElementById('modalConta');
            bootstrap.Modal.getOrCreateInstance(modalEl).show();
        }

        function escapeHtml(texto) {
            const div = document.createElement('div');
            div.textContent = texto;
            return div.innerHTML;
        }

        function processarImagemPerfil(fileInput, callback, maxSize = 200) {
            const file = fileInput && fileInput.files && fileInput.files[0];
            if (!file) {
                callback(null);
                return;
            }

            const reader = new FileReader();
            reader.onload = function(e) {
                const img = new Image();
                img.onload = function() {
                    let largura = img.width;
                    let altura = img.height;

                    if (largura > maxSize || altura > maxSize) {
                        if (largura > altura) {
                            altura = Math.round((altura * maxSize) / largura);
                            largura = maxSize;
                        } else {
                            largura = Math.round((largura * maxSize) / altura);
                            altura = maxSize;
                        }
                    }

                    const canvas = document.createElement('canvas');
                    canvas.width = largura;
                    canvas.height = altura;

                    const ctx = canvas.getContext('2d');
                    ctx.drawImage(img, 0, 0, largura, altura);

                    const mimeSaida = file.type === 'image/png' ? 'image/png' : 'image/jpeg';
                    const qualidade = mimeSaida === 'image/jpeg' ? 0.85 : undefined;
                    callback(canvas.toDataURL(mimeSaida, qualidade));
                };
                img.onerror = function() {
                    callback(e.target.result);
                };
                img.src = e.target.result;
            };
            reader.readAsDataURL(file);
        }

        function prepararFotoCadastro(form) {
            const fileInput = document.getElementById('input-foto-cadastro');
            const hiddenInput = document.getElementById('cadastro-foto-base64');
            if (!fileInput || !fileInput.files.length) return true;

            processarImagemPerfil(fileInput, function(base64) {
                hiddenInput.value = base64 || '';
                form.submit();
            });
            return false;
        }

        function prepararFotoAtualizacao(form) {
            const fileInput = document.getElementById('input-foto-atualizar');
            const hiddenInput = document.getElementById('atualizar-foto-base64');
            if (!fileInput || !fileInput.files.length) return false;

            processarImagemPerfil(fileInput, function(base64) {
                hiddenInput.value = base64 || '';
                form.submit();
            });
            return false;
        }

        const inputAtualizar = document.getElementById('input-foto-atualizar');
        if (inputAtualizar) {
            inputAtualizar.addEventListener('change', function() {
                processarImagemPerfil(this, function(base64) {
                    const preview = document.getElementById('preview-foto-atual');
                    if (preview && base64) {
                        preview.src = base64;
                        preview.style.display = 'inline-block';
                    }
                });
            });
        }

        function alternarCurtida(idDesenho) {
            fetch(`/curtir/${idDesenho}`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' }
            })
            .then(async res => {
                const data = await res.json();
                if (res.status === 401) {
                    abrirModalConta('login');
                    return;
                }
                if (data.sucesso) {
                    const btn = document.getElementById(`btn-curtir-${idDesenho}`);
                    const icone = btn.querySelector('i');
                    const contador = document.getElementById(`contador-curtidas-${idDesenho}`);

                    btn.className = `btn btn-sm rounded-pill px-3 ${data.curtiu ? 'btn-danger' : 'btn-outline-danger'}`;
                    btn.title = data.curtiu ? 'Descurtir' : 'Curtir';
                    icone.className = `fa ${data.curtiu ? 'fa-heart' : 'fa-heart-o'} me-1`;
                    contador.textContent = data.total;
                } else if (data.erro) {
                    alert(data.erro);
                }
            })
            .catch(err => console.error('Erro ao curtir:', err));
        }

        function enviarComentario(event, idDesenho) {
            event.preventDefault();
            const input = document.getElementById(`input-comentario-${idDesenho}`);
            const texto = input.value.trim();
            if (!texto) return;

            fetch(`/comentar/${idDesenho}`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ texto: texto })
            })
            .then(async res => {
                const data = await res.json();
                if (res.status === 401) {
                    abrirModalConta('login');
                    return;
                }
                if (data.sucesso) {
                    const lista = document.getElementById(`lista-comentarios-${idDesenho}`);
                    const vazio = lista.querySelector('.sem-comentarios');
                    if (vazio) vazio.remove();

                    const c = data.comentario;
                    const avatarHtml = c.foto
                        ? `<img src="${escapeHtml(c.foto)}" alt="${escapeHtml(c.usuario)}" class="comentario-avatar mt-1">`
                        : `<i class="fa fa-user-circle text-secondary mt-1" style="font-size: 1.3rem;"></i>`;

                    const novoItem = document.createElement('div');
                    novoItem.className = 'comentario-item d-flex justify-content-between align-items-start gap-2';
                    novoItem.id = `comentario-item-${c.id}`;
                    novoItem.innerHTML = `
                        <div class="d-flex align-items-start gap-2">
                            ${avatarHtml}
                            <div>
                                <strong class="d-block text-dark" style="font-size: 0.8rem;">${escapeHtml(c.usuario)}</strong>
                                <span class="text-secondary text-break">${escapeHtml(c.texto)}</span>
                            </div>
                        </div>
                        <button type="button" class="btn btn-link text-danger p-0 border-0" title="Excluir comentário" onclick="excluirComentario('${c.id}')">
                            <i class="fa fa-times"></i>
                        </button>
                    `;

                    lista.appendChild(novoItem);
                    lista.scrollTop = lista.scrollHeight;
                    input.value = '';

                    document.getElementById(`contador-comentarios-${idDesenho}`).textContent = data.total;
                } else if (data.erro) {
                    alert(data.erro);
                }
            })
            .catch(err => console.error('Erro ao comentar:', err));
        }

        function excluirComentario(idComentario) {
            fetch(`/excluir-comentario/${idComentario}`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' }
            })
            .then(res => res.json())
            .then(data => {
                if (data.sucesso) {
                    const item = document.getElementById(`comentario-item-${idComentario}`);
                    if (item) item.remove();

                    const lista = document.getElementById(`lista-comentarios-${data.id_desenho}`);
                    if (lista && lista.children.length === 0) {
                        lista.innerHTML = '<p class="text-muted small mb-0 text-center py-2 sem-comentarios">Nenhum comentário ainda.</p>';
                    }

                    const contador = document.getElementById(`contador-comentarios-${data.id_desenho}`);
                    if (contador) contador.textContent = data.total;
                } else if (data.erro) {
                    alert(data.erro);
                }
            })
            .catch(err => console.error('Erro ao excluir comentário:', err));
        }

        function alternarSeguir(autor) {
            fetch(`/seguir/${encodeURIComponent(autor)}`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' }
            })
            .then(res => res.json())
            .then(data => {
                if (data.sucesso) {
                    document.querySelectorAll(`.btn-seguir-${CSS.escape(autor)}`).forEach(btn => {
                        btn.className = `btn btn-sm rounded-pill px-3 ${data.seguindo ? 'btn-primary' : 'btn-outline-primary'} btn-seguir-${autor}`;
                        btn.innerHTML = `<i class="fa ${data.seguindo ? 'fa-check' : 'fa-user-plus'} me-1"></i><span>${data.seguindo ? 'Seguindo' : 'Seguir'}</span>`;
                    });

                    document.querySelectorAll(`.item-mural[data-autor="${CSS.escape(autor)}"]`).forEach(card => {
                        card.setAttribute('data-seguindo', data.seguindo ? 'true' : 'false');
                    });
                } else if (data.erro) {
                    alert(data.erro);
                }
            })
            .catch(err => console.error('Erro ao seguir:', err));
        }

        function filtrarMural(tipo) {
            const btnTodos = document.getElementById('filtro-todos');
            const btnSeguindo = document.getElementById('filtro-seguindo');

            btnTodos.className = tipo === 'todos'
                ? 'btn btn-light btn-sm fw-bold px-3 rounded-pill shadow-sm'
                : 'btn btn-outline-light btn-sm fw-bold px-3 rounded-pill';

            btnSeguindo.className = tipo === 'seguindo'
                ? 'btn btn-light btn-sm fw-bold px-3 rounded-pill shadow-sm'
                : 'btn btn-outline-light btn-sm fw-bold px-3 rounded-pill';

            document.querySelectorAll('.item-mural').forEach(card => {
                const exibe = tipo === 'todos' || card.getAttribute('data-seguindo') === 'true';
                card.style.display = exibe ? 'block' : 'none';
            });
        }

        document.addEventListener('DOMContentLoaded', function() {
            const temErro = document.body.dataset.erro === 'true';
            const abaInicial = document.body.dataset.aba || 'login';
            if (temErro) {
                abrirModalConta(abaInicial);
            }
        });
    </script>
</body>
</html>