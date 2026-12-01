# Sorveteria Gelatto

Site estático de uma sorveteria fictícia, servido por Nginx em Docker.

## Rodar localmente
```bash
docker compose up -d --build
```
Acesse http://localhost:8080

## Publicar no VPS
```bash
git clone <url-do-repositorio> sorveteria && cd sorveteria
docker compose up -d --build
```
Para atualizar: `git pull && docker compose up -d --build`
