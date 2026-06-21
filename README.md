# 🎬 Order Directory

Organizador automático de arquivos de vídeo para o padrão do **Jellyfin**.

## Como funciona

1. Escaneia a pasta de origem por arquivos `.mp4` e `.mkv`
2. Verifica se o nome do arquivo já está no padrão esperado (presença de `tmdbid`)
3. Caso não esteja, usa a lib **guessit** para extrair título e ano do nome do arquivo
4. Consulta a **API do TMDB** para obter os metadados do filme
5. Renomeia o arquivo para o padrão: `Título (Ano) [tmdbid-ID].ext`
6. Cria uma pasta com o nome `Título (Ano)`
7. Move o arquivo para a respectiva pasta

## Padrão de nomenclatura

```
Filme Exemplo (2024) [tmdbid-12345].mkv
└── Filme Exemplo (2024)/
    └── Filme Exemplo (2024) [tmdbid-12345].mkv
```

## Pré-requisitos

- Python >= 3.14
- Conta e chave de API na [TMDB](https://www.themoviedb.org/settings/api)

## Instalação

```bash
poetry install
```

Ou via pip:

```bash
pip install -r requirements.txt
```

## Configuração

Crie um arquivo `.env` na raiz do projeto:

```env
PATH_ROOT=/caminho/para/sua/pasta/de/videos
TMDB_API_KEY=sua_chave_api
URL_SEARCH_MOVIE=https://api.themoviedb.org/3/search/movie
```

## Uso

```bash
cd src
python main.py
```

## Estrutura do projeto

```
src/
├── main.py                  # Ponto de entrada
├── orchestrator_files.py    # Operações de arquivo (scan, rename, move)
├── provider_tmdb.py         # Integração com a API do TMDB
├── dto_movie.py             # Modelo de dados do filme
├── logger.py                # Configuração de logs
└── utils/
    ├── tools_info.py        # Extração de info do nome do arquivo (guessit)
    └── rm_images.py         # Remoção de imagens da pasta
```

## Comandos disponíveis (poe)

```bash
poe lint    # Verifica o código com ruff
poe fmt     # Formata o código com ruff
poe test    # Executa os testes com pytest
poe ci      # lint + fmt + test
```

## Logs

As operações são registradas em `log-script.log` na raiz do projeto.
