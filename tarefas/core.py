import json
from pathlib import Path

ARQUIVO = Path.home() / ".tarefas.json"


def carregar(arquivo=ARQUIVO):
    arquivo = Path(arquivo)
    if not arquivo.exists():
        return []
    return json.loads(arquivo.read_text(encoding="utf-8"))


def salvar(tarefas, arquivo=ARQUIVO):
    Path(arquivo).write_text(
        json.dumps(tarefas, ensure_ascii=False, indent=2), encoding="utf-8"
    )


def adicionar(tarefas, titulo):
    titulo = titulo.strip()
    if not titulo:
        raise ValueError("O título não pode ser vazio.")
    novo_id = max((t["id"] for t in tarefas), default=0) + 1
    tarefa = {"id": novo_id, "titulo": titulo, "feita": False}
    tarefas.append(tarefa)
    return tarefa


def concluir(tarefas, id_):
    for t in tarefas:
        if t["id"] == id_:
            t["feita"] = True
            return t
    raise KeyError(f"Tarefa {id_} não encontrada.")


def remover(tarefas, id_):
    for i, t in enumerate(tarefas):
        if t["id"] == id_:
            return tarefas.pop(i)
    raise KeyError(f"Tarefa {id_} não encontrada.")
