"""Indexa corpus_muestra/ en el vectorstore local de ChromaDB.

Uso:
    python ingestar_corpus.py
Requiere tener instaladas las dependencias de requirements-rag.txt.
"""

import sys

from servicio.vectorstore import (
    VECTORSTORE_DIR,
    VectorStoreNoDisponible,
    indexar_corpus,
)


def main():
    try:
        total = indexar_corpus()
    except VectorStoreNoDisponible as exc:
        print(f"No se pudo indexar el corpus: {exc}")
        return 1
    print(
        f"Indexados {total} fragmentos desde corpus_muestra/ "
        f"en {VECTORSTORE_DIR}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
