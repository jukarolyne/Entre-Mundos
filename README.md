# Entre Mundos

Site estático para publicar e explorar histórias sobrenaturais, fantasias e fábulas. A interface é responsiva e inclui busca, filtro por gênero e leitura em modal.

## Tecnologias

- HTML5 e CSS3
- JavaScript e jQuery para carregar as histórias com AJAX
- Bootstrap 5 para navegação, grid e modal
- JSON como fonte de dados do catálogo

As bibliotecas e fontes são carregadas por CDN, então é necessária conexão com a internet para carregá-las.

## Executar localmente

Como o catálogo é carregado via AJAX, abra o projeto em um servidor HTTP, não diretamente pelo arquivo `index.html`. Com Python instalado, execute na raiz do repositório:

```powershell
python -m http.server 8000
```

Acesse `http://localhost:8000` no navegador. Para encerrar o servidor, pressione `Ctrl+C` no terminal.

Para iniciar a API, também na raiz do repositório, inicialize o banco uma vez e inicie o servidor:

```powershell
python -m backend.app.database.init_db
uvicorn backend.app.main:app --reload
```

A inicialização cria `database/entre-mundos.db`. A API ficará disponível em `http://localhost:8000`. Esse modo requer FastAPI e Uvicorn instalados no ambiente Python.
Não execute arquivos internos, como `stories_repository.py`, diretamente; eles devem ser carregados pelo pacote da API.

## Estrutura

```text
.
├── index.html              # Página inicial e catálogo
├── equipe.html             # Página da equipe
├── assets/
│   ├── css/style.css       # Estilos responsivos
│   └── js/app.js           # Busca, filtro, modal e carregamento AJAX
├── data/stories.json       # Histórias do catálogo
└── img/                    # Imagens WebP usadas pelo site e imagens originais
```

Os nomes e as biografias em `equipe.html` ainda são campos de exemplo; substitua-os pelas informações da equipe.

## Adicionar uma história

Adicione um objeto ao array de `data/stories.json`, seguindo este formato:

```json
{
  "title": "Título da história",
  "genre": "Sobrenatural",
  "author": "Nome da pessoa autora",
  "readTime": "5 min",
  "image": "img/minha-imagem.webp",
  "imageAlt": "Descrição da imagem",
  "excerpt": "Resumo curto exibido no card.",
  "fullText": "Texto completo da história. Use\\n\\n para separar parágrafos."
}
```

Use os gêneros `Sobrenatural`, `Fantasia` ou `Fábula` para que o filtro atual os inclua. Ao adicionar um novo gênero, inclua também uma opção em `index.html`. A busca considera título, gênero e resumo.

Prefira imagens WebP redimensionadas para o uso na página. Ao trocar ou adicionar imagens, atualize os caminhos no JSON ou no CSS, conforme o local onde são utilizadas.

## Publicar no GitHub Pages

1. Envie as alterações para a branch `main`.
2. No GitHub, abra **Settings → Pages**.
3. Em **Build and deployment**, selecione **Deploy from a branch**, branch `main` e pasta `/(root)`.
4. Acompanhe o deploy em **Actions → Pages build and deployment**.

O site do repositório deve ficar disponível em `https://jukarolyne.github.io/NewProject/`, depois que o primeiro deploy terminar.

## Limitações

O catálogo é mantido manualmente em JSON. O site não tem banco de dados, autenticação ou formulário que salve histórias enviadas pelos leitores. Para receber e publicar envios diretamente pelo site, será necessário adicionar um backend ou um serviço como Supabase.
