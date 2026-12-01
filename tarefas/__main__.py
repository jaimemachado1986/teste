import argparse
import sys

from . import core


def main(argv=None):
    p = argparse.ArgumentParser(prog="tarefas", description="Gerenciador de tarefas")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("listar")
    a = sub.add_parser("add")
    a.add_argument("titulo")
    c = sub.add_parser("feito")
    c.add_argument("id", type=int)
    r = sub.add_parser("remover")
    r.add_argument("id", type=int)
    args = p.parse_args(argv)

    tarefas = core.carregar()
    try:
        if args.cmd == "listar":
            for t in tarefas:
                print(f"[{'x' if t['feita'] else ' '}] {t['id']}. {t['titulo']}")
            return 0
        if args.cmd == "add":
            t = core.adicionar(tarefas, args.titulo)
            print(f"Adicionada: {t['id']}. {t['titulo']}")
        elif args.cmd == "feito":
            core.concluir(tarefas, args.id)
            print(f"Tarefa {args.id} concluída.")
        elif args.cmd == "remover":
            core.remover(tarefas, args.id)
            print(f"Tarefa {args.id} removida.")
    except (KeyError, ValueError) as e:
        print(f"Erro: {e.args[0]}", file=sys.stderr)
        return 1
    core.salvar(tarefas)
    return 0


if __name__ == "__main__":
    sys.exit(main())
