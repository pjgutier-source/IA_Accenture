"""Integracion opcional de RAG con vectorstore ChromaDB.

Se importa chromadb de forma diferida para que el modo por omision
(RECUPERACION=local) funcione sin dependencias pesadas ni red.
"""

from pathlib import Path

from servicio.corpus import CORPUS_DIR, cargar_documentos

VECTORSTORE_DIR = Path("data/chroma_db")
COLECCION = "drillfield_corpus"


class VectorStoreNoDisponible(Exception):
    """ChromaDB no esta instalado o el indice aun no fue ingestado."""


def _importar_chromadb():
    try:
        import chromadb
    except Exception as exc:  # ImportError o fallo nativo de dependencias
        raise VectorStoreNoDisponible(
            "chromadb no esta disponible; instala requirements-rag.txt"
        ) from exc
    return chromadb


def indexar_corpus(
    corpus_dir: Path = CORPUS_DIR,
    persist_dir: Path = VECTORSTORE_DIR,
) -> int:
    """Indexa los parrafos de corpus_muestra/ en ChromaDB."""
    chromadb = _importar_chromadb()
    documentos = cargar_documentos(corpus_dir)
    if not documentos:
        raise VectorStoreNoDisponible(
            f"no hay documentos en {corpus_dir}"
        )
    persist_dir.mkdir(parents=True, exist_ok=True)
    cliente = chromadb.PersistentClient(path=str(persist_dir))
    try:
        cliente.delete_collection(COLECCION)
    except Exception:
        pass
    coleccion = cliente.create_collection(COLECCION)

    ids, textos, metadatos = [], [], []
    for doc in documentos:
        for i, parrafo in enumerate(doc["parrafos"]):
            ids.append(f"{doc['fuente']}::{i}")
            textos.append(parrafo)
            metadatos.append({"fuente": doc["fuente"], "chunk": i})
    coleccion.add(ids=ids, documents=textos, metadatas=metadatos)
    return len(ids)


def buscar_similares(
    pregunta: str,
    k: int = 2,
    persist_dir: Path = VECTORSTORE_DIR,
) -> list[dict]:
    """Busca fragmentos similares en ChromaDB y devuelve contratos Fragmento."""
    chromadb = _importar_chromadb()
    if not persist_dir.is_dir():
        raise VectorStoreNoDisponible(
            f"no existe el indice en {persist_dir}; ejecuta ingestar_corpus.py"
        )
    cliente = chromadb.PersistentClient(path=str(persist_dir))
    try:
        coleccion = cliente.get_collection(COLECCION)
    except Exception as exc:
        raise VectorStoreNoDisponible(
            "la coleccion no esta indexada; ejecuta ingestar_corpus.py"
        ) from exc

    res = coleccion.query(query_texts=[pregunta], n_results=k)
    docs = (res.get("documents") or [[]])[0]
    metas = (res.get("metadatas") or [[]])[0]
    return [
        {"fuente": meta.get("fuente", "desconocido"), "texto": texto}
        for texto, meta in zip(docs, metas)
        if texto
    ]
