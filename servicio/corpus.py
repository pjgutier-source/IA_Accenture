"""Lectura de documentos de muestra anonimizados en corpus_muestra/.

Usa solo libreria estandar (zipfile + ElementTree para .docx) para no
sumar dependencias al contenedor ni a la prueba en frio.
"""

from pathlib import Path
import xml.etree.ElementTree as ET
import zipfile

CORPUS_DIR = Path(__file__).resolve().parent.parent / "corpus_muestra"
NS = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}


def leer_docx(ruta: Path) -> list[str]:
    """Extrae los parrafos no vacios de un archivo .docx."""
    with zipfile.ZipFile(ruta) as zf:
        root = ET.fromstring(zf.read("word/document.xml"))
    parrafos = []
    for p in root.findall(".//w:p", NS):
        texto = "".join(t.text or "" for t in p.findall(".//w:t", NS)).strip()
        if texto:
            parrafos.append(texto)
    return parrafos


def leer_markdown(ruta: Path) -> list[str]:
    """Extrae parrafos no vacios de un archivo .md o .txt."""
    lineas = [
        ln.strip()
        for ln in ruta.read_text(encoding="utf-8").splitlines()
        if ln.strip() and not ln.strip().startswith("#")
    ]
    return lineas


def cargar_documentos(directorio: Path = CORPUS_DIR) -> list[dict]:
    """Carga todos los documentos tecnicos de muestra (excluye README.md)."""
    if not directorio.is_dir():
        return []
    docs = []
    for ruta in sorted(directorio.iterdir()):
        if not ruta.is_file() or ruta.name.lower() == "readme.md":
            continue
        sufijo = ruta.suffix.lower()
        if sufijo == ".docx":
            parrafos = leer_docx(ruta)
        elif sufijo in (".md", ".txt"):
            parrafos = leer_markdown(ruta)
        else:
            continue
        if parrafos:
            docs.append(
                {
                    "fuente": ruta.name,
                    "parrafos": parrafos,
                    "texto": " ".join(parrafos),
                }
            )
    return docs


def parrafo_de(
    nombre: str, indice: int = 1, directorio: Path = CORPUS_DIR
) -> str | None:
    """Devuelve un parrafo puntual de un documento del corpus, o None."""
    ruta = directorio / nombre
    if not ruta.is_file():
        return None
    parrafos = (
        leer_docx(ruta)
        if ruta.suffix.lower() == ".docx"
        else leer_markdown(ruta)
    )
    if 0 <= indice < len(parrafos):
        return parrafos[indice]
    return parrafos[0] if parrafos else None
