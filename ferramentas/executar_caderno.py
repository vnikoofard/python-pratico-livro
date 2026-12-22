"""Executa cadernos como o build do site: sem tela e pulando as células `skip-execution`.

Uso (na raiz do repositório):

    python ferramentas/executar_caderno.py capitulos/02-adivinhar-um-numero/pratica.ipynb [...]

Cada caderno roda na pasta do seu capítulo, com DISPLAY removido do ambiente. O arquivo
não é alterado (o caderno continua guardado sem saídas). Termina com código 1 se alguma
célula falhar.
"""
import os
import sys
from pathlib import Path

import nbformat
from nbclient import NotebookClient
from nbclient.exceptions import CellExecutionError


def executar(caminho: Path) -> bool:
    nb = nbformat.read(caminho, as_version=4)
    puladas = 0
    for celula in nb.cells:
        if celula.cell_type == "code" and "skip-execution" in celula.metadata.get("tags", []):
            celula.source = "pass"
            puladas += 1
    for var in ("DISPLAY", "WAYLAND_DISPLAY"):
        os.environ.pop(var, None)
    os.environ["MPLBACKEND"] = "Agg"
    cliente = NotebookClient(nb, timeout=600, kernel_name="python3",
                             resources={"metadata": {"path": str(caminho.parent)}})
    try:
        cliente.execute()
    except CellExecutionError as erro:
        print(f"FALHOU {caminho}:\n{str(erro)[:3000]}")
        return False
    print(f"ok {caminho} ({len(nb.cells)} células, {puladas} puladas)")
    return True


if __name__ == "__main__":
    resultados = [executar(Path(p)) for p in sys.argv[1:]]
    sys.exit(0 if all(resultados) else 1)
