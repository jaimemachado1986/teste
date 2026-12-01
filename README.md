# Meu Site

Site simples de uma página (HTML + CSS, sem dependências).

## Ver no computador
Abra o `index.html` no navegador, ou rode `python3 -m http.server 8000` e acesse http://localhost:8000.

## Publicar no VPS
```bash
git clone <url-do-repositorio> /var/www/meusite
cd /var/www/meusite && git pull   # para atualizar depois
```
Aponte o Nginx (ou Apache) para essa pasta.
