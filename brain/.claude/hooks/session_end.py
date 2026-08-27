import json
import os

import _branch

PLACEHOLDER = "[preenchido automaticamente pelo /project:end-session]"


def main():
    session_file = _branch.session_file_name()
    if not os.path.isfile(session_file):
        print("{}")
        return

    with open(session_file, encoding="utf-8") as fh:
        content = fh.read()

    if PLACEHOLDER in content:
        print(json.dumps({
            "systemMessage": (
                "Sessao encerrada sem rodar /project:end-session -- o resumo desta "
                "sessao nao foi salvo em brain/notas/01-sessoes/ e as pendencias "
                "nao foram atualizadas."
            )
        }))
    else:
        print("{}")


if __name__ == "__main__":
    main()
