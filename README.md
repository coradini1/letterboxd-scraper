# Letterboxd Scraper

Um scraper Python que extrai informações de filmes (título e ano) da sua watchlist do Letterboxd. Desenvolvido para ser utilizado em conjunto com downloaders automáticos de filmes via torrent.

## Descrição

Este projeto automatiza a coleta de dados de filmes da sua watchlist no Letterboxd, gerando um arquivo com o nome e ano de cada filme. Isso é especialmente útil para quem deseja automatizar o download de conteúdo.

## Características

- Scrape automático da watchlist do Letterboxd
- Navegação automática por múltiplas páginas
- Extração de título e ano de lançamento dos filmes
- Rastreamento de filmes já processados (evita duplicatas)
- Tratamento de erros e rate limiting
- Output em arquivo de texto para integração com outras ferramentas

## Requisitos

- Python 3.6+
- `requests`
- `beautifulsoup4`

## Instalação

```bash
git clone https://github.com/seu-usuario/letterboxd-scraper.git
cd letterboxd-scraper
pip install -r requirements.txt
```

## Configuração

Abra o arquivo `letterboxd_scraper.py` e configure:

```python
WATCHLIST_URL = "https://letterboxd.com/seu-usuario/watchlist/"  # Substitua 'seu-usuario' pelo seu username
BUSCAS_FILE = "buscas.txt"  # Arquivo de output
PAUSE_PER_FILM = 1  # Pausa em segundos entre requisições (respeitar o servidor)
```

## Uso

```bash
python letterboxd_scraper.py
```

O script irá:
1. Fazer scrape de todos os filmes em sua watchlist
2. Para cada filme, extrair o título e ano de lançamento
3. Salvar os dados em `buscas.txt` (um filme por linha: "Título Ano")
4. Manter um registro em `processed.json` para evitar reprocessamento

## Output

Arquivo `buscas.txt`:
```
Inception 2010
The Dark Knight 2008
Interstellar 2014
```

## Aviso Legal

Este projeto é fornecido para fins educacionais. Respeite o `robots.txt` do Letterboxd e os termos de serviço. O uso responsável inclui:
- Não fazer requisições excessivas (ajuste `PAUSE_PER_FILM` adequadamente)
- Usar um User-Agent apropriado
- Respeitar a infraestrutura do servidor

## Contribuições

Contribuições são bem-vindas! Sinta-se livre para abrir issues ou pull requests.
