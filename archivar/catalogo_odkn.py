"""Generador del catálogo federado ODKN v0.4 / OKF v0.3 para geodatos.

Produce, sin dependencias externas (solo biblioteca estándar de Python 3.12):
- ``bundles/catalogo/``: hub federado con los 4 planos ODKN v0.4 / OKF v0.3
  (servicios OGC, conceptos, reglas, clasificaciones con CSV locales y
  Data Package, datasets índice, variables Contract-First y computaciones
  DuckDB).
- ``bundles/<fuente>/`` (o ``bundles/<fuente>_01/``, ``_02/``, ... cuando
  supera ``MAX_DATASETS_PER_BUNDLE``): bundles hermanos por geoservidor
  publicado en ``archivar/publicados/`` más la colección histórica
  ``geobolivia_2021``.
- ``bundles/bundles.json`` y ``bundles/README.md``: registro y guía de uso.

Uso desde CLI:
    python3 -m archivar.catalogo_odkn build [--fuente SLUG]... [--solo-catalogo]
    python3 -m archivar.catalogo_odkn validate [--bundle NOMBRE]... [--odkn-bin RUTA]
    python3 -m archivar.catalogo_odkn pack --out DIR [--bundle NOMBRE]...
"""

from __future__ import annotations

import argparse
import concurrent.futures
import csv
import hashlib
import io
import json
import math
import os
import re
import shutil
import subprocess
import sys
import unicodedata
from pathlib import Path
from typing import Any, Iterable, Optional
from urllib.parse import quote

REPO_ROOT: Path = Path(__file__).resolve().parent.parent
BUNDLES_DIR: Path = REPO_ROOT / "bundles"
MAX_DATASETS_PER_BUNDLE: int = 450
BASE_URI_ROOT: str = "https://andres-chirinos.github.io/geodatos/odkn/"
RAW_REPO_BASE: str = "https://raw.githubusercontent.com/andres-chirinos/geodatos/master"
GENERATOR_ACTOR: str = "geodatos-odkn/0.1.0"

DEFAULT_FALLBACK_DATE: str = "2026-12-12"
DEFAULT_MAX_BYTES_HINT: int = 1_048_576  # 1 MiB fallback cuando no existe tamaño conocido
DEFAULT_WFS_MAX_FEATURES: int = 10_000
DEFAULT_WMS_MAX_BYTES: int = 10_485_760

STANDARD_PREFIXES: dict[str, str] = {
    "geodatos": BASE_URI_ROOT,
    "dct": "http://purl.org/dc/terms/",
    "dcat": "http://www.w3.org/ns/dcat#",
    "skos": "http://www.w3.org/2004/02/skos/core#",
    "prov": "http://www.w3.org/ns/prov#",
    "wikidata": "https://www.wikidata.org/entity/",
    "epsg": "https://epsg.io/",
}

GITATTRIBUTES_CONTENT: str = "* text=auto eol=lf\n"

_VALID_SLUG_RE = re.compile(r"^[a-z0-9][a-z0-9_-]*$")
_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
_DATA_SERVICE_SELECTOR_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9:._/-]{0,255}$")
_HTTP_IRI_RE = re.compile(r"^https?://[^\s/?#]+(/[^\s?#]*)?(\?[^\s#]*)?(#[^\s]*)?$")
_HTTPS_REF_RE = re.compile(r"^https://[^\s\x00-\x1f\x7f\\]+$")
_SHA256_HEX_RE = re.compile(r"^[a-fA-F0-9]{64}$")
_SAFE_YAML_KEY_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9_-]*$")
_AMBIGUOUS_YAML_KEYS = frozenset({"yes", "no", "on", "off", "y", "n", "true", "false", "null"})
_HTML_COMMENT_RE = re.compile(r"<!--[\s\S]*?-->")
_MD_LINK_RE = re.compile(r"(?<!!)\[([^\]]*)\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)")
_MD_FOOTNOTE_RE = re.compile(r"\[\^([^\]\s]+)\]")
_SCHEME_RE = re.compile(r"^[a-zA-Z][a-zA-Z0-9+.-]*:")
_SHARD_DIR_RE = re.compile(r"^(.+)_(\d{2})$")


# ---------------------------------------------------------------------------
# Utilidades de saneamiento, identificadores y serialización YAML 1.2 / JSON
# ---------------------------------------------------------------------------


def slugify_id(text: str) -> str:
    """Convierte texto arbitrario a un identificador ASCII estricto `^[a-z0-9][a-z0-9_-]*$`."""
    raw = str(text or "")
    normalized = unicodedata.normalize("NFKD", raw).encode("ascii", "ignore").decode("ascii")
    slug = re.sub(r"[^a-z0-9_-]+", "_", normalized.lower()).strip("_-")
    if not slug:
        return "item"
    return slug


def sanitize_text(text: Any) -> str:
    """Elimina caracteres invisibles IPI, comentarios HTML y normaliza saltos a LF."""
    if text is None:
        return ""
    s = str(text).replace("\r\n", "\n").replace("\r", "\n")
    # Eliminar caracteres IPI (Unicode tags, BiDi overrides y zero-width/BOM)
    cleaned_chars: list[str] = []
    for ch in s:
        cp = ord(ch)
        if 0xE0000 <= cp <= 0xE007F:
            continue
        if (0x202A <= cp <= 0x202E) or (0x2066 <= cp <= 0x2069):
            continue
        if cp in (0x200B, 0x200C, 0x200D, 0xFEFF):
            continue
        if cp < 0x20 and ch not in ("\n", "\t"):
            continue
        if cp == 0x7F:
            continue
        cleaned_chars.append(ch)
    s = "".join(cleaned_chars)
    # Neutralizar comentarios HTML completos o fragmentos sueltos
    s = _HTML_COMMENT_RE.sub(" ", s)
    s = s.replace("<!--", " ").replace("-->", " ")
    return s.strip()


def sanitize_inline(text: Any, max_len: int = 0) -> str:
    """Normaliza texto a una sola línea limpia apta para títulos y descripciones."""
    s = re.sub(r"\s+", " ", sanitize_text(text)).strip()
    if max_len > 0 and len(s) > max_len:
        s = s[: max_len - 1].rstrip() + "…"
    return s


def sanitize_prose(text: Any) -> str:
    """Sanea texto libre de terceros para insertarlo en prosa Markdown sin romper enlaces ni notas."""
    s = sanitize_text(text)
    if not s:
        return ""
    # Neutralizar referencias de notas al pie que no correspondan a sources[]
    s = _MD_FOOTNOTE_RE.sub(r"[\^\1]", s)

    # Neutralizar enlaces Markdown relativos potencialmente rotos (dejar URLs externas válidas)
    def _clean_link(match: re.Match[str]) -> str:
        label, target = match.group(1), match.group(2)
        if _SCHEME_RE.match(target):
            return match.group(0)
        return f"{label} ({target})" if label else target

    s = _MD_LINK_RE.sub(_clean_link, s)
    return s


def format_rfc3339_date(date_str: Optional[str], fallback: str = DEFAULT_FALLBACK_DATE) -> str:
    """Convierte ``YYYY-MM-DD`` en marca RFC 3339 UTC ``YYYY-MM-DDT00:00:00Z``."""
    raw = str(date_str or "").strip()
    if _DATE_RE.match(raw):
        return f"{raw}T00:00:00Z"
    if len(raw) >= 10 and _DATE_RE.match(raw[:10]):
        return f"{raw[:10]}T00:00:00Z"
    return f"{fallback}T00:00:00Z"


def extract_date_day(date_str: Optional[str], fallback: str = DEFAULT_FALLBACK_DATE) -> str:
    raw = str(date_str or "").strip()
    if len(raw) >= 10 and _DATE_RE.match(raw[:10]):
        return raw[:10]
    return fallback


def is_valid_http_uri(url: str) -> bool:
    return bool(url) and bool(_HTTP_IRI_RE.match(url))


def is_valid_https_ref(url: str) -> bool:
    return bool(url) and bool(_HTTPS_REF_RE.match(url)) and bool(_HTTP_IRI_RE.match(url))


def is_valid_selector(selector: str) -> bool:
    if not selector or ".." in selector:
        return False
    return bool(_DATA_SERVICE_SELECTOR_RE.match(selector))


def is_valid_wgs84_bbox(bbox: Any) -> Optional[list[float]]:
    """Valida ``[west, south, east, north]`` en WGS84 estricto (RFC 7946)."""
    if not isinstance(bbox, (list, tuple)) or len(bbox) != 4:
        return None
    vals: list[float] = []
    for v in bbox:
        if isinstance(v, bool) or not isinstance(v, (int, float)):
            return None
        fv = float(v)
        if not math.isfinite(fv):
            return None
        vals.append(fv)
    west, south, east, north = vals
    if not (-180.0 <= west <= east <= 180.0 and -90.0 <= south <= north <= 90.0):
        return None
    return [round(west, 6), round(south, 6), round(east, 6), round(north, 6)]


def _parse_positive_int(value: Any) -> Optional[int]:
    if value is None or value == "" or isinstance(value, bool):
        return None
    try:
        iv = int(float(value))
    except (ValueError, TypeError):
        return None
    return iv if iv > 0 else None


def _extract_sha256(value: Any) -> Optional[str]:
    if not isinstance(value, str):
        return None
    s = value.strip()
    if s.lower().startswith("sha256:"):
        s = s[7:].strip()
    elif s.startswith("1220") and len(s) == 68:
        # Multihash STAC sha2-256 (0x12 0x20 + 32 bytes hex)
        s = s[4:]
    if _SHA256_HEX_RE.match(s):
        return s.lower()
    return None


def _yaml_key(key: str) -> str:
    k = str(key)
    if _SAFE_YAML_KEY_RE.match(k) and k.lower() not in _AMBIGUOUS_YAML_KEYS:
        return k
    return json.dumps(k, ensure_ascii=False)


def _yaml_scalar(value: Any) -> str:
    if value is None:
        return "null"
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, int):
        return str(value)
    if isinstance(value, float):
        if not math.isfinite(value):
            return "null"
        return repr(value)
    return json.dumps(str(value), ensure_ascii=False)


def _is_scalar(value: Any) -> bool:
    return value is None or isinstance(value, (bool, int, float, str))


def _dump_yaml_lines(obj: Any, indent: int = 0) -> list[str]:
    pad = " " * indent
    if isinstance(obj, dict):
        if not obj:
            return [f"{pad}{{}}"]
        lines: list[str] = []
        for k, v in obj.items():
            if v is None:
                continue
            yk = _yaml_key(k)
            if _is_scalar(v):
                lines.append(f"{pad}{yk}: {_yaml_scalar(v)}")
            elif isinstance(v, list):
                if not v:
                    lines.append(f"{pad}{yk}: []")
                elif all(isinstance(x, (int, float)) and not isinstance(x, bool) for x in v) and len(v) <= 6:
                    inline = ", ".join(_yaml_scalar(x) for x in v)
                    lines.append(f"{pad}{yk}: [{inline}]")
                else:
                    lines.append(f"{pad}{yk}:")
                    lines.extend(_dump_yaml_lines(v, indent + 2))
            elif isinstance(v, dict):
                if not v:
                    lines.append(f"{pad}{yk}: {{}}")
                else:
                    lines.append(f"{pad}{yk}:")
                    lines.extend(_dump_yaml_lines(v, indent + 2))
            else:
                lines.append(f"{pad}{yk}: {_yaml_scalar(v)}")
        return lines
    if isinstance(obj, list):
        if not obj:
            return [f"{pad}[]"]
        lines = []
        for item in obj:
            if _is_scalar(item):
                lines.append(f"{pad}- {_yaml_scalar(item)}")
            elif isinstance(item, dict):
                filtered = [(k, v) for k, v in item.items() if v is not None]
                if not filtered:
                    lines.append(f"{pad}- {{}}")
                    continue
                first_k, first_v = filtered[0]
                yk0 = _yaml_key(first_k)
                if _is_scalar(first_v):
                    lines.append(f"{pad}- {yk0}: {_yaml_scalar(first_v)}")
                elif isinstance(first_v, list) and not first_v:
                    lines.append(f"{pad}- {yk0}: []")
                elif isinstance(first_v, dict) and not first_v:
                    lines.append(f"{pad}- {yk0}: {{}}")
                else:
                    lines.append(f"{pad}- {yk0}:")
                    lines.extend(_dump_yaml_lines(first_v, indent + 4))
                for k, v in filtered[1:]:
                    yk = _yaml_key(k)
                    if _is_scalar(v):
                        lines.append(f"{pad}  {yk}: {_yaml_scalar(v)}")
                    elif isinstance(v, list):
                        if not v:
                            lines.append(f"{pad}  {yk}: []")
                        elif all(isinstance(x, (int, float)) and not isinstance(x, bool) for x in v) and len(v) <= 6:
                            inline = ", ".join(_yaml_scalar(x) for x in v)
                            lines.append(f"{pad}  {yk}: [{inline}]")
                        else:
                            lines.append(f"{pad}  {yk}:")
                            lines.extend(_dump_yaml_lines(v, indent + 4))
                    elif isinstance(v, dict):
                        if not v:
                            lines.append(f"{pad}  {yk}: {{}}")
                        else:
                            lines.append(f"{pad}  {yk}:")
                            lines.extend(_dump_yaml_lines(v, indent + 4))
                    else:
                        lines.append(f"{pad}  {yk}: {_yaml_scalar(v)}")
            else:
                lines.append(f"{pad}-")
                lines.extend(_dump_yaml_lines(item, indent + 2))
        return lines
    return [f"{pad}{_yaml_scalar(obj)}"]


def dump_frontmatter(meta: dict[str, Any]) -> str:
    """Serializa un mapeo como frontmatter YAML 1.2 seguro sin dependencias externas."""
    lines = _dump_yaml_lines(meta, indent=0)
    return "---\n" + "\n".join(lines) + "\n---\n"


def render_markdown(frontmatter: Optional[dict[str, Any]], body: str) -> str:
    """Renderiza un documento Markdown UTF-8 con saltos LF."""
    body_clean = body.replace("\r\n", "\n").replace("\r", "\n").strip("\n")
    if frontmatter is None:
        return body_clean + "\n"
    return dump_frontmatter(frontmatter) + "\n" + body_clean + "\n"


def _write_text(path: Path, text: str) -> bytes:
    path.parent.mkdir(parents=True, exist_ok=True)
    data = text.replace("\r\n", "\n").replace("\r", "\n").encode("utf-8")
    path.write_bytes(data)
    return data


def _write_json(path: Path, obj: Any) -> bytes:
    text = json.dumps(obj, ensure_ascii=False, indent=2) + "\n"
    return _write_text(path, text)


def _write_csv(path: Path, fieldnames: list[str], rows: list[dict[str, Any]]) -> bytes:
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=fieldnames, lineterminator="\n")
    writer.writeheader()
    for row in rows:
        safe_row = {}
        for k in fieldnames:
            val = sanitize_inline(row.get(k, ""))
            # Evitar prefijos de fórmula en CSV (ODKN-W015)
            if val and val[0] in ("=", "+", "-", "@") and not re.match(r"^-?\d+(\.\d+)?$", val):
                val = "'" + val
            safe_row[k] = val
        writer.writerow(safe_row)
    return _write_text(path, buf.getvalue())


def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def _count_files(directory: Path) -> int:
    return sum(1 for p in directory.rglob("*") if p.is_file())


def _policy_doc(concept_id: str) -> dict[str, Any]:
    return {
        "schema_version": "0.3",
        "concept_id": concept_id,
        "authoritative": False,
        "access_tier_hint": "L0",
        "client_guardrails": {
            "allow_external_llm_context": True,
            "has_personal_data": False,
        },
    }


def _write_policy(bundle_dir: Path, concept_id: str) -> None:
    path = bundle_dir / ".odkn" / "policy" / f"{concept_id}.policy.json"
    _write_json(path, _policy_doc(concept_id))


def _write_access(bundle_dir: Path, concept_id: str, resources: list[dict[str, Any]]) -> None:
    if not resources:
        return
    path = bundle_dir / ".odkn" / "access" / f"{concept_id}.access.json"
    _write_json(
        path,
        {
            "schema_version": "0.4",
            "concept_id": concept_id,
            "resources": resources,
        },
    )


def _render_footnotes(sources: list[dict[str, Any]]) -> str:
    lines = []
    for src in sources:
        sid = src["id"]
        title = sanitize_inline(src.get("title") or sid)
        res = src["resource"]
        lines.append(f"[^{sid}]: {title} (`{res}`).")
    return "\n".join(lines)


def _reset_dir(path: Path) -> None:
    if path.exists():
        shutil.rmtree(path)
    path.mkdir(parents=True, exist_ok=True)


# ---------------------------------------------------------------------------
# Lectura de fuentes de datos del repositorio geodatos
# ---------------------------------------------------------------------------


def _load_directorio(repo_root: Path) -> list[dict[str, Any]]:
    path = repo_root / "descubrir" / "directorio.json"
    if not path.is_file():
        return []
    raw = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(raw, list):
        return []
    return raw


def _directorio_by_slug(repo_root: Path) -> dict[str, dict[str, Any]]:
    out: dict[str, dict[str, Any]] = {}
    for entry in _load_directorio(repo_root):
        nombre = str(entry.get("nombre") or "").strip()
        if not nombre:
            continue
        out[slugify_id(nombre)] = entry
    return out


def _load_paquetes_index(repo_root: Path) -> tuple[dict[tuple[str, str], dict[str, str]], str]:
    path = repo_root / "archivar" / "paquetes.csv"
    index: dict[tuple[str, str], dict[str, str]] = {}
    max_date = ""
    if not path.is_file():
        return index, DEFAULT_FALLBACK_DATE
    with path.open("r", encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            gs = (row.get("geoserver") or "").strip()
            nombre = (row.get("nombre") or "").strip()
            if gs and nombre:
                index[(gs, nombre)] = row
            fa = (row.get("fecha_archivado") or "").strip()
            if _DATE_RE.match(fa) and fa > max_date:
                max_date = fa
    return index, max_date or DEFAULT_FALLBACK_DATE


def _load_blacklist(repo_root: Path) -> list[str]:
    path = repo_root / "archivar" / "blacklist.json"
    if not path.is_file():
        return []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return []
    return sorted(str(x) for x in (data.get("geoservers") or []) if str(x).strip())


def _archive_download_url(item: str, filename: str) -> str:
    return f"https://archive.org/download/{quote(item, safe='')}/{quote(filename, safe='')}"


def _raw_repo_url(rel_posix: str) -> str:
    encoded = "/".join(quote(part, safe="") for part in rel_posix.lstrip("/").split("/"))
    return f"{RAW_REPO_BASE}/{encoded}"


# ---------------------------------------------------------------------------
# Construcción de servicios OGC compartida entre catálogo y bundles hermanos
# ---------------------------------------------------------------------------


def _build_service_artifacts(
    bundle_dir: Path,
    *,
    src_slug: str,
    geoserver_name: str,
    descripcion: str,
    ows: str,
    wms: bool,
    wfs: bool,
    has_stac_catalog: bool,
    timestamp_rfc3339: str,
    in_hub: bool,
    sibling_bundle_ids: Optional[list[str]] = None,
    dataset_count: int = 0,
    custom_source: Optional[dict[str, str]] = None,
) -> None:
    concept_id = f"services/{src_slug}"
    desc_clean = sanitize_inline(descripcion) or geoserver_name
    ows_clean = sanitize_inline(ows)
    valid_ows = is_valid_http_uri(ows_clean)
    https_ows = is_valid_https_ref(ows_clean)

    contracts: list[dict[str, Any]] = []
    access_resources: list[dict[str, Any]] = []

    if valid_ows and wfs:
        wfs_cap = f"{ows_clean}?service=WFS&request=GetCapabilities"
        contracts.append({"standard": "ogc-wfs/1.0.0", "ref": wfs_cap})
        if https_ows:
            access_resources.append(
                {
                    "id": "ogc-wfs",
                    "access_kind": "data-service",
                    "endpoint_uri": ows_clean,
                    "conforms_to": "https://www.ogc.org/standards/wfs",
                    "resource_selector": "GetCapabilities",
                    "supported_formats": ["application/json", "application/gml+xml"],
                    "capabilities": ["bbox-filter", "pagination"],
                    "contract_ref": wfs_cap,
                    "max_features_hint": DEFAULT_WFS_MAX_FEATURES,
                    "read_only": True,
                    "connector_id": "ogc-wfs",
                }
            )

    if valid_ows and wms:
        wms_cap = f"{ows_clean}?service=WMS&request=GetCapabilities"
        contracts.append({"standard": "ogc-wms/1.3.0", "ref": wms_cap})
        if https_ows:
            access_resources.append(
                {
                    "id": "ogc-wms",
                    "access_kind": "data-service",
                    "endpoint_uri": ows_clean,
                    "conforms_to": "https://www.ogc.org/standards/wms",
                    "resource_selector": "GetCapabilities",
                    "supported_formats": ["image/png", "application/xml"],
                    "capabilities": ["bbox-filter"],
                    "contract_ref": wms_cap,
                    "max_bytes_hint": DEFAULT_WMS_MAX_BYTES,
                    "read_only": True,
                    "connector_id": "ogc-wms",
                }
            )

    metadata_entries: list[dict[str, Any]] = []
    if has_stac_catalog:
        metadata_entries.append(
            {
                "standard": "stac/1.1.0",
                "ref": _raw_repo_url(f"archivar/publicados/{src_slug}/catalog.json"),
                "format": "application/json",
                "publisher": {"name": desc_clean},
            }
        )
    elif valid_ows:
        metadata_entries.append(
            {
                "standard": "dcat/3.0",
                "ref": ows_clean,
                "publisher": {"name": desc_clean},
            }
        )

    relations: list[dict[str, Any]] = [
        {"predicate": "dct:spatial", "ref": "wikidata:Q750"},
    ]
    if in_hub:
        relations.append({"predicate": "dcat:theme", "path": "/concepts/servicios-ogc-bolivia.md"})
        for bid in sibling_bundle_ids or []:
            relations.append({"predicate": "skos:related", "ref": f"geodatos:{bid}/"})
    else:
        relations.append({"predicate": "dcat:theme", "ref": "geodatos:catalogo/concepts/servicios-ogc-bolivia"})
        if custom_source is None:
            relations.append({"predicate": "skos:exactMatch", "ref": f"geodatos:catalogo/services/{src_slug}"})

    sources: list[dict[str, Any]] = []
    if in_hub:
        sources.append(
            {
                "id": "directorio",
                "resource": "/classifications/geoservidores_bolivia.csv",
                "title": "Directorio de geoservidores de Bolivia",
            }
        )
    elif custom_source is not None:
        sources.append(custom_source)
    else:
        sources.append(
            {
                "id": "directorio",
                "resource": _raw_repo_url("descubrir/directorio.json"),
                "title": "Directorio de geoservidores de Bolivia (descubrir/directorio.json)",
            }
        )
    if valid_ows:
        sources.append(
            {
                "id": "ows",
                "resource": ows_clean,
                "title": f"Endpoint OGC OWS de {geoserver_name}",
            }
        )

    x_odkn: dict[str, Any] = {
        "class": "service",
        "labels": {
            "pref_label": {"es": desc_clean},
            "alt_label": [geoserver_name] if geoserver_name != desc_clean else [src_slug],
        },
        "relations": relations,
    }
    if metadata_entries:
        x_odkn["metadata"] = metadata_entries
    if contracts:
        x_odkn["contracts"] = contracts

    tags = ["service", "ogc", "bolivia", "TLP:CLEAR"]
    if wfs:
        tags.append("wfs")
    if wms:
        tags.append("wms")

    fm: dict[str, Any] = {
        "type": "Service",
        "title": desc_clean,
        "description": sanitize_inline(
            f"Servicio geográfico {geoserver_name} ({desc_clean}) registrado en el catálogo geodatos de Bolivia."
        ),
        "tags": tags,
        "sources": sources,
        "generated": {"by": GENERATOR_ACTOR, "at": timestamp_rfc3339},
        "x-odkn": x_odkn,
    }

    src_cite = f"[^{sources[0]['id']}]"
    ows_cite = "[^ows]" if valid_ows else ""
    status_bits = []
    status_bits.append("WFS activo" if wfs else "WFS inactivo")
    status_bits.append("WMS activo" if wms else "WMS inactivo")
    if valid_ows:
        protocol_note = "HTTPS" if https_ows else "HTTP (sin descriptor data-service Layer 2 por requerir HTTPS)"
        endpoint_line = f"- **Endpoint OWS:** `{ows_clean}` ({protocol_note}){ows_cite}"
    else:
        endpoint_line = "- **Endpoint OWS:** No aplica (colección histórica archivada en Archive.org)."

    body_lines = [
        f"# {desc_clean}",
        "",
        f"Servicio institucional identificado como `{geoserver_name}` en el inventario de geoservidores de Bolivia.{src_cite}",
        "",
        "## Estado y capacidades",
        "",
        endpoint_line,
        f"- **Servicios declarados:** {', '.join(status_bits)}.",
        f"- **Datasets archivados:** {dataset_count}.",
    ]
    if sibling_bundle_ids:
        bundles_str = ", ".join(f"`geodatos:{b}/`" for b in sibling_bundle_ids)
        body_lines.append(f"- **Bundles hermanos:** {bundles_str}.")
    if has_stac_catalog:
        body_lines.append(
            f"- **Catálogo STAC:** [`catalog.json`]({_raw_repo_url(f'archivar/publicados/{src_slug}/catalog.json')})."
        )
    body_lines.extend(["", _render_footnotes(sources)])

    _write_text(bundle_dir / "services" / f"{src_slug}.md", render_markdown(fm, "\n".join(body_lines)))
    if access_resources:
        _write_access(bundle_dir, concept_id, access_resources)
    _write_policy(bundle_dir, concept_id)


# ---------------------------------------------------------------------------
# Construcción de bundles hermanos por geoservidor y geobolivia_2021
# ---------------------------------------------------------------------------


def _cleanup_stale_source_bundles(bundles_dir: Path, src_slug: str, keep_ids: set[str]) -> list[str]:
    """Elimina directorios obsoletos de una fuente cuando cambia su fragmentación."""
    removed: list[str] = []
    if not bundles_dir.is_dir():
        return removed
    for child in sorted(bundles_dir.iterdir()):
        if not child.is_dir():
            continue
        name = child.name
        if name in keep_ids:
            continue
        if name == src_slug:
            shutil.rmtree(child)
            removed.append(name)
            continue
        m = _SHARD_DIR_RE.match(name)
        if m and m.group(1) == src_slug:
            shutil.rmtree(child)
            removed.append(name)
    return removed


def _extract_bbox_for_dataset(metadata: dict[str, Any], collection: Optional[dict[str, Any]]) -> Optional[list[float]]:
    if isinstance(collection, dict):
        extent = collection.get("extent")
        if isinstance(extent, dict):
            spatial = extent.get("spatial")
            if isinstance(spatial, dict):
                bboxes = spatial.get("bbox")
                if isinstance(bboxes, list) and bboxes:
                    valid = is_valid_wgs84_bbox(bboxes[0])
                    if valid is not None:
                        return valid
    raw_bbox = metadata.get("bbox")
    if isinstance(raw_bbox, dict):
        candidate = [
            raw_bbox.get("min_x"),
            raw_bbox.get("min_y"),
            raw_bbox.get("max_x"),
            raw_bbox.get("max_y"),
        ]
        return is_valid_wgs84_bbox(candidate)
    if isinstance(raw_bbox, list):
        return is_valid_wgs84_bbox(raw_bbox)
    return None


def _write_sibling_bundle(
    bundle_dir: Path,
    *,
    bundle_id: str,
    src_slug: str,
    geoserver_name: str,
    fuente_titulo: str,
    ows: str,
    wms: bool,
    wfs: bool,
    has_stac_catalog: bool,
    shard: int,
    total_shards: int,
    records: list[dict[str, Any]],
    kind: str,
    custom_service_source: Optional[dict[str, str]] = None,
) -> dict[str, Any]:
    _reset_dir(bundle_dir)
    _write_text(bundle_dir / ".gitattributes", GITATTRIBUTES_CONTENT)

    dates = [extract_date_day(r.get("fecha_archivado")) for r in records]
    max_day = max(dates) if dates else DEFAULT_FALLBACK_DATE
    bundle_ts = format_rfc3339_date(max_day)

    shard_suffix = f" (parte {shard:02d}/{total_shards:02d})" if total_shards > 1 else ""
    bundle_title = sanitize_inline(f"{fuente_titulo}{shard_suffix}")
    bundle_desc = sanitize_inline(
        f"Bundle ODKN v0.4 / OKF v0.3 con {len(records)} datasets archivados de {geoserver_name} ({fuente_titulo}){shard_suffix}."
    )

    root_fm: dict[str, Any] = {
        "okf_version": "0.3",
        "title": bundle_title,
        "description": bundle_desc,
        "license": "CC0-1.0",
        "x-odkn": {
            "base_uri": f"{BASE_URI_ROOT}{bundle_id}/",
            "tlp_ceiling": "TLP:CLEAR",
            "prefixes": dict(STANDARD_PREFIXES),
        },
    }
    root_body = "\n".join(
        [
            f"# {bundle_title}",
            "",
            bundle_desc,
            "",
            "## Navegación",
            "",
            f"- [Servicio proveedor ({geoserver_name})](services/{src_slug}.md)",
            f"- [Índice de datasets ({len(records)})](datasets/index.md)",
            f"- [Catálogo federado raíz (`geodatos:catalogo/`)]({BASE_URI_ROOT}catalogo/)",
        ]
    )
    _write_text(bundle_dir / "index.md", render_markdown(root_fm, root_body))

    log_body = "\n".join(
        [
            f"# Registro de cambios — {bundle_id}",
            "",
            f"## {max_day}",
            "",
            f"- Generado bundle hermano `{bundle_id}` con {len(records)} datasets de `{geoserver_name}`"
            + (f" (fragmento {shard} de {total_shards})." if total_shards > 1 else "."),
        ]
    )
    _write_text(bundle_dir / "log.md", render_markdown(None, log_body))

    # Servicio proveedor
    _write_text(
        bundle_dir / "services" / "index.md",
        render_markdown(
            None,
            "\n".join(
                [
                    f"# Servicio proveedor — {bundle_id}",
                    "",
                    f"- [{fuente_titulo} (`{geoserver_name}`)]({src_slug}.md)",
                ]
            ),
        ),
    )
    _build_service_artifacts(
        bundle_dir,
        src_slug=src_slug,
        geoserver_name=geoserver_name,
        descripcion=fuente_titulo,
        ows=ows,
        wms=wms,
        wfs=wfs,
        has_stac_catalog=has_stac_catalog,
        timestamp_rfc3339=bundle_ts,
        in_hub=False,
        dataset_count=len(records),
        custom_source=custom_service_source,
    )

    # Datasets
    ds_index_lines = [
        f"# Datasets — {bundle_title}",
        "",
        f"Total en este bundle: {len(records)} datasets.",
        "",
    ]

    for rec in records:
        slug_ds = rec["slug"]
        concept_id = f"datasets/{slug_ds}"
        nombre = sanitize_inline(rec["nombre"]) or slug_ds
        titulo = sanitize_inline(rec["titulo"]) or nombre
        desc_raw = sanitize_prose(rec.get("descripcion") or "")
        desc_line = sanitize_inline(desc_raw, max_len=300) or sanitize_inline(
            f"Capa vectorial {nombre} de {fuente_titulo} archivada en Archive.org."
        )
        fecha_day = extract_date_day(rec.get("fecha_archivado"), fallback=max_day)
        fecha_ts = format_rfc3339_date(fecha_day)
        archive_item = rec["archive_item"]
        archive_details_url = f"https://archive.org/details/{quote(archive_item, safe='')}"

        sources: list[dict[str, Any]] = [
            {
                "id": "archive",
                "resource": archive_details_url,
                "title": f"Ítem archivado en Archive.org ({archive_item})",
            },
            {
                "id": "metadata",
                "resource": rec["metadata_url"],
                "title": rec["metadata_title"],
            },
        ]
        if rec.get("datapackage_url"):
            sources.append(
                {
                    "id": "datapackage",
                    "resource": rec["datapackage_url"],
                    "title": "Descriptor Frictionless Data Package del dataset",
                }
            )

        x_metadata: list[dict[str, Any]] = []
        if rec.get("collection_url"):
            x_metadata.append(
                {
                    "standard": "stac/1.1.0",
                    "ref": rec["collection_url"],
                    "format": "application/json",
                    "publisher": {"name": fuente_titulo},
                }
            )
        if rec.get("datapackage_url"):
            x_metadata.append(
                {
                    "standard": "datapackage/2.0",
                    "ref": rec["datapackage_url"],
                    "format": "application/json",
                    "publisher": {"name": fuente_titulo},
                }
            )

        x_contracts: list[dict[str, Any]] = []
        if rec.get("datapackage_url"):
            x_contracts.append(
                {
                    "standard": "tableschema/datapackage",
                    "ref": rec["datapackage_url"],
                    "format": "application/json",
                }
            )

        distributions: list[dict[str, Any]] = []
        primary_dist_url: Optional[str] = None
        primary_dist_id: str = "geojson"
        primary_bytes: int = DEFAULT_MAX_BYTES_HINT
        primary_caps: list[str] = ["spatial-bbox"]

        if rec.get("geoparquet_url") and is_valid_https_ref(rec["geoparquet_url"]):
            gp_entry: dict[str, Any] = {
                "ref": rec["geoparquet_url"],
                "media_type": "application/vnd.apache.parquet",
                "format": "geoparquet",
            }
            if rec.get("bytes_geoparquet"):
                gp_entry["byte_size"] = rec["bytes_geoparquet"]
            if rec.get("sha256_geoparquet"):
                gp_entry["sha256"] = rec["sha256_geoparquet"]
            distributions.append(gp_entry)
            primary_dist_url = rec["geoparquet_url"]
            primary_dist_id = "geoparquet"
            primary_bytes = rec.get("bytes_geoparquet") or DEFAULT_MAX_BYTES_HINT
            primary_caps = ["spatial-bbox", "column-projection"]

        if rec.get("geojson_url") and is_valid_https_ref(rec["geojson_url"]):
            gj_entry: dict[str, Any] = {
                "ref": rec["geojson_url"],
                "media_type": "application/geo+json",
                "format": "geojson",
            }
            if rec.get("bytes_geojson"):
                gj_entry["byte_size"] = rec["bytes_geojson"]
            distributions.append(gj_entry)
            if primary_dist_url is None:
                primary_dist_url = rec["geojson_url"]
                primary_dist_id = "geojson"
                primary_bytes = rec.get("bytes_geojson") or DEFAULT_MAX_BYTES_HINT
                primary_caps = ["spatial-bbox"]

        if rec.get("pmtiles_url") and is_valid_https_ref(rec["pmtiles_url"]):
            pm_entry: dict[str, Any] = {
                "ref": rec["pmtiles_url"],
                "media_type": "application/vnd.pmtiles",
                "format": "pmtiles",
            }
            if rec.get("bytes_pmtiles"):
                pm_entry["byte_size"] = rec["bytes_pmtiles"]
            if rec.get("sha256_pmtiles"):
                pm_entry["sha256"] = rec["sha256_pmtiles"]
            distributions.append(pm_entry)

        alt_labels = [x for x in (nombre, archive_item) if x and x != titulo]
        x_odkn: dict[str, Any] = {
            "class": "data",
            "labels": {
                "pref_label": {"es": titulo},
                "alt_label": alt_labels or [slug_ds],
            },
            "distributions": distributions,
            "lineage": [
                {
                    "relation": "prov:wasDerivedFrom",
                    "path": f"/services/{src_slug}.md",
                }
            ],
            "relations": [
                {"predicate": "dct:spatial", "ref": "wikidata:Q750"},
                {
                    "predicate": "dcat:theme",
                    "ref": "geodatos:catalogo/concepts/datos-geograficos-bolivia",
                },
            ],
        }
        if x_metadata:
            x_odkn["metadata"] = x_metadata
        if x_contracts:
            x_odkn["contracts"] = x_contracts
        if rec.get("bbox"):
            x_odkn["coverage"] = {"spatial_bbox": rec["bbox"]}

        tags = ["dataset", "geodatos", "bolivia", src_slug]
        if rec.get("geoparquet_url"):
            tags.append("geoparquet")
        if rec.get("pmtiles_url"):
            tags.append("pmtiles")
        if not rec.get("geoparquet_url"):
            tags.append("geojson")
        tags.append("TLP:CLEAR")

        fm: dict[str, Any] = {
            "type": "Dataset",
            "title": titulo,
            "description": desc_line,
            "tags": tags,
            "sources": sources,
            "generated": {"by": GENERATOR_ACTOR, "at": fecha_ts},
            "x-odkn": x_odkn,
        }

        body_parts = [
            f"# {titulo}",
            "",
            desc_raw if desc_raw else desc_line,
            "",
            "## Ficha técnica",
            "",
            f"- **Capa original:** `{nombre}`[^metadata]",
            f"- **Fuente:** [{fuente_titulo}](../services/{src_slug}.md)",
            f"- **Ítem Archive.org:** [`{archive_item}`]({archive_details_url})[^archive]",
            f"- **Fecha de archivado:** `{fecha_day}`",
        ]
        if rec.get("epsg"):
            body_parts.append(f"- **EPSG declarado:** `EPSG:{rec['epsg']}`")
        if rec.get("n_features") is not None:
            body_parts.append(f"- **Número de entidades:** {rec['n_features']}")
        if rec.get("bbox"):
            w, s, e, n = rec["bbox"]
            body_parts.append(f"- **Extensión WGS84:** `[{w}, {s}, {e}, {n}]`")
        if rec.get("datapackage_url"):
            body_parts.append(f"- **Esquema tabular (Data Package):** `{rec['datapackage_url']}`[^datapackage]")
        body_parts.extend(["", _render_footnotes(sources)])

        _write_text(bundle_dir / "datasets" / f"{slug_ds}.md", render_markdown(fm, "\n".join(body_parts)))

        # Layer 2 (.access.json)
        access_resources: list[dict[str, Any]] = []
        if primary_dist_url:
            tab_res: dict[str, Any] = {
                "id": primary_dist_id,
                "access_kind": "tabular-descriptor",
                "distribution_ref": primary_dist_url,
                "connector_id": "duckdb-spatial" if primary_dist_id == "geoparquet" else "duckdb-tabular",
                "capabilities": primary_caps,
                "max_bytes_hint": max(int(primary_bytes), 1),
            }
            if rec.get("datapackage_url") and is_valid_https_ref(rec["datapackage_url"]):
                tab_res["contract_ref"] = rec["datapackage_url"]
            access_resources.append(tab_res)

        if (
            wfs
            and is_valid_https_ref(ows)
            and is_valid_selector(nombre)
        ):
            n_feat = _parse_positive_int(rec.get("n_features"))
            access_resources.append(
                {
                    "id": "ogc-wfs",
                    "access_kind": "data-service",
                    "endpoint_uri": ows,
                    "conforms_to": "https://www.ogc.org/standards/wfs",
                    "resource_selector": nombre,
                    "supported_formats": ["application/json", "application/gml+xml"],
                    "capabilities": ["bbox-filter", "pagination"],
                    "max_features_hint": n_feat if n_feat else DEFAULT_WFS_MAX_FEATURES,
                    "read_only": True,
                    "connector_id": "ogc-wfs",
                }
            )

        _write_access(bundle_dir, concept_id, access_resources)
        _write_policy(bundle_dir, concept_id)

        ds_index_lines.append(f"- [{titulo}]({slug_ds}.md) (`{nombre}`)")

    _write_text(bundle_dir / "datasets" / "index.md", render_markdown(None, "\n".join(ds_index_lines)))

    return {
        "id": bundle_id,
        "path": f"bundles/{bundle_id}",
        "kind": kind,
        "geoserver": geoserver_name,
        "geoserver_slug": src_slug,
        "shard": shard,
        "total_shards": total_shards,
        "base_uri": f"{BASE_URI_ROOT}{bundle_id}/",
        "dataset_count": len(records),
        "file_count": _count_files(bundle_dir),
    }


def construir_fuente(
    geoserver_slug: str,
    repo_root: Path = REPO_ROOT,
    bundles_dir: Path = BUNDLES_DIR,
    *,
    directorio_map: Optional[dict[str, dict[str, Any]]] = None,
    paquetes_index: Optional[dict[tuple[str, str], dict[str, str]]] = None,
    max_datasets_per_bundle: int = MAX_DATASETS_PER_BUNDLE,
) -> list[dict[str, Any]]:
    """Construye el/los bundle(s) hermano(s) de una fuente publicada en ``archivar/publicados/``."""
    src_slug = slugify_id(geoserver_slug)
    src_dir = repo_root / "archivar" / "publicados" / src_slug
    if not src_dir.is_dir():
        _cleanup_stale_source_bundles(bundles_dir, src_slug, set())
        return []

    dir_map = directorio_map if directorio_map is not None else _directorio_by_slug(repo_root)
    if paquetes_index is None:
        paquetes_index, _ = _load_paquetes_index(repo_root)

    dir_entry = dir_map.get(src_slug, {})
    has_stac_catalog = (src_dir / "catalog.json").is_file()

    records: list[dict[str, Any]] = []
    seen_slugs: set[str] = set()
    first_meta: dict[str, Any] = {}

    for ds_dir in sorted(p for p in src_dir.iterdir() if p.is_dir()):
        meta_path = ds_dir / "metadata.json"
        if not meta_path.is_file():
            continue
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
        if not first_meta:
            first_meta = meta

        raw_slug = ds_dir.name if _VALID_SLUG_RE.match(ds_dir.name) else slugify_id(ds_dir.name)
        slug_ds = raw_slug
        if slug_ds in seen_slugs:
            suffix = hashlib.sha1(f"{src_slug}/{ds_dir.name}".encode("utf-8")).hexdigest()[:8]
            slug_ds = f"{raw_slug}_{suffix}"
        seen_slugs.add(slug_ds)

        gs_name = str(meta.get("geoserver") or dir_entry.get("nombre") or src_slug).strip()
        nombre = str(meta.get("nombre") or ds_dir.name).strip()
        archive_item = str(meta.get("archive_item") or f"geodatosbolivia_{src_slug}_{slug_ds}").strip()
        paq_row = paquetes_index.get((gs_name, nombre), {})

        dp_path = ds_dir / "datapackage.json"
        col_path = ds_dir / "collection.json"
        dp_data: Optional[dict[str, Any]] = None
        col_data: Optional[dict[str, Any]] = None
        if dp_path.is_file():
            try:
                dp_data = json.loads(dp_path.read_text(encoding="utf-8"))
            except Exception:
                dp_data = None
        if col_path.is_file():
            try:
                col_data = json.loads(col_path.read_text(encoding="utf-8"))
            except Exception:
                col_data = None

        bytes_gp = _parse_positive_int(paq_row.get("bytes_geoparquet"))
        bytes_gj = _parse_positive_int(paq_row.get("bytes_geojson"))
        bytes_pm = _parse_positive_int(paq_row.get("bytes_pmtiles"))
        sha256_gp: Optional[str] = None
        sha256_pm: Optional[str] = None

        if isinstance(dp_data, dict):
            resources = dp_data.get("resources")
            if isinstance(resources, list) and resources and isinstance(resources[0], dict):
                r0 = resources[0]
                if bytes_gp is None:
                    bytes_gp = _parse_positive_int(r0.get("bytes"))
                sha256_gp = _extract_sha256(r0.get("hash"))

        has_pmtiles_asset = False
        if isinstance(col_data, dict):
            assets = col_data.get("assets") or {}
            if isinstance(assets, dict):
                data_asset = assets.get("data")
                if isinstance(data_asset, dict):
                    if bytes_gp is None:
                        bytes_gp = _parse_positive_int(data_asset.get("file:size"))
                    if sha256_gp is None:
                        sha256_gp = _extract_sha256(data_asset.get("file:checksum"))
                pm_asset = assets.get("pmtiles")
                if isinstance(pm_asset, dict):
                    has_pmtiles_asset = True
                    if bytes_pm is None:
                        bytes_pm = _parse_positive_int(pm_asset.get("file:size"))
                    sha256_pm = _extract_sha256(pm_asset.get("file:checksum"))

        has_geoparquet = bool(
            dp_data is not None
            or col_data is not None
            or bytes_gp is not None
            or str(paq_row.get("normalizado") or "").strip().lower() == "true"
        )
        # En archivar/actualizar.py todo dataset archivado sube dataset.geoparquet y dataset.geojson
        # Si no está en paquetes.csv (ej. los 22 directorios de abt_geo), ambos existen o al menos dataset.geoparquet/dataset.geojson.
        gp_url = _archive_download_url(archive_item, "dataset.geoparquet") if (has_geoparquet or not paq_row) else None
        gj_url = _archive_download_url(archive_item, "dataset.geojson") if (bytes_gj is not None or gp_url is None) else None
        pm_url = _archive_download_url(archive_item, "dataset.pmtiles") if (bytes_pm is not None or has_pmtiles_asset) else None

        n_features_val = _parse_positive_int(meta.get("n_features"))
        if n_features_val is None:
            n_features_val = _parse_positive_int(paq_row.get("n_features"))

        epsg_val = _parse_positive_int(meta.get("epsg")) or _parse_positive_int(paq_row.get("epsg"))

        records.append(
            {
                "slug": slug_ds,
                "nombre": nombre,
                "titulo": meta.get("titulo") or paq_row.get("titulo") or nombre,
                "descripcion": meta.get("descripcion") or paq_row.get("descripcion") or "",
                "fecha_archivado": meta.get("fecha_archivado") or paq_row.get("fecha_archivado") or DEFAULT_FALLBACK_DATE,
                "archive_item": archive_item,
                "epsg": epsg_val,
                "n_features": n_features_val,
                "bbox": _extract_bbox_for_dataset(meta, col_data),
                "metadata_url": _raw_repo_url(f"archivar/publicados/{src_slug}/{ds_dir.name}/metadata.json"),
                "metadata_title": f"Metadatos de {nombre} en geodatos",
                "datapackage_url": (
                    _raw_repo_url(f"archivar/publicados/{src_slug}/{ds_dir.name}/datapackage.json")
                    if dp_data is not None
                    else None
                ),
                "collection_url": (
                    _raw_repo_url(f"archivar/publicados/{src_slug}/{ds_dir.name}/collection.json")
                    if col_data is not None
                    else None
                ),
                "geoparquet_url": gp_url,
                "bytes_geoparquet": bytes_gp,
                "sha256_geoparquet": sha256_gp,
                "geojson_url": gj_url,
                "bytes_geojson": bytes_gj,
                "pmtiles_url": pm_url,
                "bytes_pmtiles": bytes_pm,
                "sha256_pmtiles": sha256_pm,
            }
        )

    if not records:
        _cleanup_stale_source_bundles(bundles_dir, src_slug, set())
        return []

    records.sort(key=lambda r: r["slug"])

    geoserver_name = str(dir_entry.get("nombre") or first_meta.get("geoserver") or src_slug).strip()
    fuente_titulo = sanitize_inline(dir_entry.get("descripcion") or first_meta.get("fuente") or geoserver_name)
    ows = str(dir_entry.get("ows") or first_meta.get("ows") or "").strip()
    wms = bool(dir_entry.get("wms", False))
    wfs = bool(dir_entry.get("wfs", False))

    chunks = [records[i : i + max_datasets_per_bundle] for i in range(0, len(records), max_datasets_per_bundle)]
    total_shards = len(chunks)
    bundle_ids = [src_slug] if total_shards == 1 else [f"{src_slug}_{idx:02d}" for idx in range(1, total_shards + 1)]
    _cleanup_stale_source_bundles(bundles_dir, src_slug, set(bundle_ids))

    metas: list[dict[str, Any]] = []
    for idx, (bid, chunk) in enumerate(zip(bundle_ids, chunks), start=1):
        meta_out = _write_sibling_bundle(
            bundles_dir / bid,
            bundle_id=bid,
            src_slug=src_slug,
            geoserver_name=geoserver_name,
            fuente_titulo=fuente_titulo,
            ows=ows,
            wms=wms,
            wfs=wfs,
            has_stac_catalog=has_stac_catalog,
            shard=idx,
            total_shards=total_shards,
            records=chunk,
            kind="provider",
        )
        metas.append(meta_out)
    return metas


def construir_geobolivia_2021(
    repo_root: Path = REPO_ROOT,
    bundles_dir: Path = BUNDLES_DIR,
    *,
    max_datasets_per_bundle: int = MAX_DATASETS_PER_BUNDLE,
) -> list[dict[str, Any]]:
    """Construye los bundles hermanos de la colección histórica ``geobolivia_2021``."""
    src_slug = "geobolivia_2021"
    csv_path = repo_root / "archivar" / "geobolivia_2021" / "catalogo.csv"
    if not csv_path.is_file():
        _cleanup_stale_source_bundles(bundles_dir, src_slug, set())
        return []

    records: list[dict[str, Any]] = []
    seen_slugs: set[str] = set()
    catalog_raw_url = _raw_repo_url("archivar/geobolivia_2021/catalogo.csv")

    with csv_path.open("r", encoding="utf-8", newline="") as f:
        for row_idx, row in enumerate(csv.DictReader(f)):
            nombre = (row.get("nombre") or "").strip()
            archive_item = (row.get("archive_item") or "").strip()
            base_slug = slugify_id(nombre or archive_item or f"capa_{row_idx}")
            slug_ds = base_slug
            if slug_ds in seen_slugs:
                key = f"{archive_item}|{nombre}|{row_idx}"
                suffix = hashlib.sha1(key.encode("utf-8")).hexdigest()[:8]
                slug_ds = f"{base_slug}_{suffix}"
            seen_slugs.add(slug_ds)

            gj_url = (row.get("geojson_url") or "").strip() or None
            gp_url = (row.get("geoparquet_url") or "").strip() or None
            size_bytes = _parse_positive_int(row.get("size_bytes"))
            if not gj_url and not gp_url and archive_item:
                gj_url = _archive_download_url(archive_item, f"{nombre}.geojson")

            records.append(
                {
                    "slug": slug_ds,
                    "nombre": nombre or slug_ds,
                    "titulo": (row.get("titulo") or "").strip() or nombre or slug_ds,
                    "descripcion": (row.get("descripcion") or "").strip(),
                    "fecha_archivado": (row.get("fecha_archivado") or "").strip() or "2021-04-28",
                    "archive_item": archive_item or slug_ds,
                    "epsg": None,
                    "n_features": None,
                    "bbox": None,
                    "metadata_url": catalog_raw_url,
                    "metadata_title": "Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv)",
                    "datapackage_url": None,
                    "collection_url": None,
                    "geoparquet_url": gp_url,
                    "bytes_geoparquet": size_bytes if gp_url else None,
                    "sha256_geoparquet": None,
                    "geojson_url": gj_url,
                    "bytes_geojson": size_bytes,
                    "pmtiles_url": None,
                    "bytes_pmtiles": None,
                    "sha256_pmtiles": None,
                }
            )

    if not records:
        _cleanup_stale_source_bundles(bundles_dir, src_slug, set())
        return []

    records.sort(key=lambda r: r["slug"])
    chunks = [records[i : i + max_datasets_per_bundle] for i in range(0, len(records), max_datasets_per_bundle)]
    total_shards = len(chunks)
    bundle_ids = [src_slug] if total_shards == 1 else [f"{src_slug}_{idx:02d}" for idx in range(1, total_shards + 1)]
    _cleanup_stale_source_bundles(bundles_dir, src_slug, set(bundle_ids))

    metas: list[dict[str, Any]] = []
    for idx, (bid, chunk) in enumerate(zip(bundle_ids, chunks), start=1):
        meta_out = _write_sibling_bundle(
            bundles_dir / bid,
            bundle_id=bid,
            src_slug=src_slug,
            geoserver_name="geobolivia.2021",
            fuente_titulo="GeoBolivia — Archivo histórico 2021",
            ows="",
            wms=False,
            wfs=False,
            has_stac_catalog=False,
            shard=idx,
            total_shards=total_shards,
            records=chunk,
            kind="historical",
            custom_service_source={
                "id": "catalogo-geobolivia-2021",
                "resource": catalog_raw_url,
                "title": "Catálogo histórico GeoBolivia 2021",
            },
        )
        metas.append(meta_out)
    return metas


# ---------------------------------------------------------------------------
# Construcción del Hub Federado: bundles/catalogo/
# ---------------------------------------------------------------------------


def _build_hub_classifications(
    bundle_dir: Path,
    directorio: list[dict[str, Any]],
    bundles_by_src: dict[str, list[dict[str, Any]]],
    published_slugs: set[str],
    catalog_ts: str,
) -> None:
    cls_dir = bundle_dir / "classifications"
    cls_dir.mkdir(parents=True, exist_ok=True)

    # 1. geoservidores_bolivia.csv
    gs_fields = [
        "code",
        "geoserver",
        "label",
        "ows",
        "wms",
        "wfs",
        "publicado",
        "datasets_archivados",
        "bundles",
    ]
    gs_rows: list[dict[str, Any]] = []
    for entry in sorted(directorio, key=lambda d: slugify_id(d.get("nombre") or "")):
        nombre = str(entry.get("nombre") or "").strip()
        slug = slugify_id(nombre)
        sb = bundles_by_src.get(slug, [])
        ds_count = sum(int(b.get("dataset_count") or 0) for b in sb)
        bundle_list = ";".join(b["id"] for b in sb)
        gs_rows.append(
            {
                "code": slug,
                "geoserver": nombre,
                "label": sanitize_inline(entry.get("descripcion") or nombre),
                "ows": str(entry.get("ows") or "").strip(),
                "wms": "true" if entry.get("wms") else "false",
                "wfs": "true" if entry.get("wfs") else "false",
                "publicado": "true" if slug in published_slugs else "false",
                "datasets_archivados": str(ds_count),
                "bundles": bundle_list,
            }
        )
    gs_csv_bytes = _write_csv(cls_dir / "geoservidores_bolivia.csv", gs_fields, gs_rows)
    gs_csv_sha = _sha256_bytes(gs_csv_bytes)

    # 2. sistemas_referencia_bolivia.csv
    crs_fields = ["code", "epsg_code", "label", "zone", "units", "usage_in_geodatos"]
    crs_rows = [
        {
            "code": "4326",
            "epsg_code": "EPSG:4326",
            "label": "WGS 84 geográfico",
            "zone": "Global",
            "units": "grados",
            "usage_in_geodatos": "CRS canónico de salida para GeoParquet, GeoJSON y extensiones STAC/ODKN.",
        },
        {
            "code": "32719",
            "epsg_code": "EPSG:32719",
            "label": "WGS 84 / UTM zona 19S",
            "zone": "Oeste de Bolivia (La Paz, Oruro, Potosí, Pando occidental)",
            "units": "metros",
            "usage_in_geodatos": "Zona UTM candidata en la inferencia de CRS para coordenadas métricas occidentales.",
        },
        {
            "code": "32720",
            "epsg_code": "EPSG:32720",
            "label": "WGS 84 / UTM zona 20S",
            "zone": "Centro de Bolivia (Cochabamba, Chuquisaca, Tarija, Beni, Santa Cruz oeste)",
            "units": "metros",
            "usage_in_geodatos": "Zona UTM predominante en la inferencia de CRS para cobertura central boliviana.",
        },
        {
            "code": "32721",
            "epsg_code": "EPSG:32721",
            "label": "WGS 84 / UTM zona 21S",
            "zone": "Este de Bolivia (Santa Cruz oriental, Pantanal)",
            "units": "metros",
            "usage_in_geodatos": "Zona UTM candidata para capas proyectadas en el oriente boliviano.",
        },
        {
            "code": "3857",
            "epsg_code": "EPSG:3857",
            "label": "WGS 84 / Pseudo-Mercator",
            "zone": "Global web",
            "units": "metros",
            "usage_in_geodatos": "CRS detectado en servicios web y utilizado para teselación vectorial PMTiles.",
        },
    ]
    crs_csv_bytes = _write_csv(cls_dir / "sistemas_referencia_bolivia.csv", crs_fields, crs_rows)
    crs_csv_sha = _sha256_bytes(crs_csv_bytes)

    # 3. motivos_omision_normalizacion.csv
    om_fields = ["code", "label", "stage", "description"]
    om_rows = [
        {
            "code": "crs",
            "label": "CRS no inferible o fuera de Bolivia",
            "stage": "normalizacion-geoparquet",
            "description": "La capa no pudo reproyectarse de forma confiable a EPSG:4326 dentro de los límites de Bolivia.",
        },
        {
            "code": "geometria",
            "label": "Geometría vacía o inválida",
            "stage": "normalizacion-geoparquet",
            "description": "El archivo contiene geometrías vacías, corruptas o incompatibles con la escritura GeoParquet.",
        },
        {
            "code": "pmtiles",
            "label": "Fallo en generación de teselas PMTiles",
            "stage": "generacion-pmtiles",
            "description": "La generación de dataset.pmtiles fue omitida por límites técnicos o error de teselado.",
        },
    ]
    om_csv_bytes = _write_csv(cls_dir / "motivos_omision_normalizacion.csv", om_fields, om_rows)
    om_csv_sha = _sha256_bytes(om_csv_bytes)

    # classifications/datapackage.json
    cls_dp = {
        "$schema": "https://datapackage.org/profiles/2.0/datapackage.json",
        "name": "geodatos_bolivia_clasificaciones",
        "title": "Clasificaciones controladas del catálogo geodatos de Bolivia",
        "resources": [
            {
                "name": "geoservidores_bolivia",
                "type": "table",
                "path": "geoservidores_bolivia.csv",
                "format": "csv",
                "mediatype": "text/csv",
                "bytes": len(gs_csv_bytes),
                "hash": f"sha256:{gs_csv_sha}",
                "schema": {
                    "fields": [
                        {"name": "code", "type": "string", "description": "Identificador slug normalizado del geoservidor."},
                        {"name": "geoserver", "type": "string", "description": "Nombre clave del geoservidor en descubrir/directorio.json."},
                        {"name": "label", "type": "string", "description": "Descripción institucional del geoservidor."},
                        {"name": "ows", "type": "string", "description": "URL base del endpoint OGC OWS."},
                        {"name": "wms", "type": "boolean", "description": "Indica si el servicio WMS está activo."},
                        {"name": "wfs", "type": "boolean", "description": "Indica si el servicio WFS está activo."},
                        {"name": "publicado", "type": "boolean", "description": "Indica si posee datasets en archivar/publicados/."},
                        {"name": "datasets_archivados", "type": "integer", "description": "Cantidad de datasets archivados en bundles hermanos."},
                        {"name": "bundles", "type": "string", "description": "Lista de IDs de bundles hermanos separados por punto y coma."},
                    ]
                },
            },
            {
                "name": "sistemas_referencia_bolivia",
                "type": "table",
                "path": "sistemas_referencia_bolivia.csv",
                "format": "csv",
                "mediatype": "text/csv",
                "bytes": len(crs_csv_bytes),
                "hash": f"sha256:{crs_csv_sha}",
                "schema": {
                    "fields": [
                        {"name": "code", "type": "string", "description": "Código numérico EPSG."},
                        {"name": "epsg_code", "type": "string", "description": "Identificador estándar EPSG:<código>."},
                        {"name": "label", "type": "string", "description": "Nombre oficial del sistema de referencia espacial."},
                        {"name": "zone", "type": "string", "description": "Ámbito geográfico en Bolivia."},
                        {"name": "units", "type": "string", "description": "Unidad de coordenadas."},
                        {"name": "usage_in_geodatos", "type": "string", "description": "Rol del CRS dentro de los pipelines de geodatos."},
                    ]
                },
            },
            {
                "name": "motivos_omision_normalizacion",
                "type": "table",
                "path": "motivos_omision_normalizacion.csv",
                "format": "csv",
                "mediatype": "text/csv",
                "bytes": len(om_csv_bytes),
                "hash": f"sha256:{om_csv_sha}",
                "schema": {
                    "fields": [
                        {"name": "code", "type": "string", "description": "Código de motivo registrado en normalizar_omitidos.csv."},
                        {"name": "label", "type": "string", "description": "Etiqueta corta del motivo."},
                        {"name": "stage", "type": "string", "description": "Etapa del pipeline donde ocurre la omisión."},
                        {"name": "description", "type": "string", "description": "Descripción técnica del criterio de omisión."},
                    ]
                },
            },
        ],
    }
    cls_dp_bytes = _write_json(cls_dir / "datapackage.json", cls_dp)
    cls_dp_sha = _sha256_bytes(cls_dp_bytes)

    specs = [
        (
            "geoservidores_bolivia",
            "Clasificador de Geoservidores de Bolivia",
            f"Lista controlada de {len(gs_rows)} geoservidores institucionales registrados en geodatos con su estado OGC y mapeo a bundles hermanos.",
            gs_csv_sha,
            len(gs_csv_bytes),
            "Catálogo tabular generado dinámicamente desde `descubrir/directorio.json` y el inventario de bundles hermanos.",
            [{"predicate": "dct:spatial", "ref": "wikidata:Q750"}],
        ),
        (
            "sistemas_referencia_bolivia",
            "Sistemas de Referencia Espacial de Bolivia (EPSG)",
            "Lista controlada de códigos EPSG utilizados en la inferencia y normalización espacial de capas bolivianas.",
            crs_csv_sha,
            len(crs_csv_bytes),
            "Incluye `EPSG:4326` (salida canónica), las zonas UTM `EPSG:32719`, `EPSG:32720` y `EPSG:32721` que cubren Bolivia y `EPSG:3857` para teselas web.",
            [
                {"predicate": "dct:spatial", "ref": "wikidata:Q750"},
                {"predicate": "skos:related", "ref": "epsg:4326"},
            ],
        ),
        (
            "motivos_omision_normalizacion",
            "Motivos de Omisión en Normalización",
            "Taxonomía controlada de motivos (`crs`, `geometria`, `pmtiles`) por los que un dataset se omite durante la normalización.",
            om_csv_sha,
            len(om_csv_bytes),
            "Gobierna el campo `tipo` en `archivar/normalizar_omitidos.csv` y se enlaza con la regla de normalización GeoParquet.",
            [{"predicate": "skos:related", "path": "/rules/normalizacion-geoparquet.md"}],
        ),
    ]

    idx_lines = ["# Clasificaciones controladas", ""]
    for cid_name, title, desc, csv_sha, csv_size, prose, relations in specs:
        concept_id = f"classifications/{cid_name}"
        sources = [
            {
                "id": "dp-clasificaciones",
                "resource": "/classifications/datapackage.json",
                "title": "Data Package de clasificaciones controladas",
            }
        ]
        fm = {
            "type": "Classification",
            "title": title,
            "description": desc,
            "resource": f"/classifications/{cid_name}.csv",
            "tags": ["classification", "geodatos", "bolivia", "TLP:CLEAR"],
            "sources": sources,
            "generated": {"by": GENERATOR_ACTOR, "at": catalog_ts},
            "x-odkn": {
                "class": "data",
                "metadata": [
                    {
                        "standard": "datapackage/2.0",
                        "path": "/classifications/datapackage.json",
                        "sha256": cls_dp_sha,
                        "format": "application/json",
                    }
                ],
                "contracts": [
                    {
                        "standard": "tableschema/datapackage",
                        "path": "/classifications/datapackage.json",
                        "sha256": cls_dp_sha,
                        "format": "application/json",
                    }
                ],
                "distributions": [
                    {
                        "path": f"/classifications/{cid_name}.csv",
                        "sha256": csv_sha,
                        "media_type": "text/csv",
                        "format": "csv",
                        "byte_size": csv_size,
                    }
                ],
                "relations": relations,
            },
        }
        body = "\n".join(
            [
                f"# {title}",
                "",
                f"{prose}[^dp-clasificaciones]",
                "",
                f"Los registros viven en `{cid_name}.csv` y su esquema físico se declara en `datapackage.json` siguiendo el principio Contract-First.",
                "",
                _render_footnotes(sources),
            ]
        )
        _write_text(cls_dir / f"{cid_name}.md", render_markdown(fm, body))
        _write_access(
            bundle_dir,
            concept_id,
            [
                {
                    "id": "csv-local",
                    "access_kind": "tabular-descriptor",
                    "distribution_ref": f"classifications/{cid_name}.csv",
                    "contract_ref": "classifications/datapackage.json",
                    "connector_id": "duckdb-tabular",
                    "capabilities": ["column-projection"],
                    "max_bytes_hint": max(csv_size, 1),
                }
            ],
        )
        _write_policy(bundle_dir, concept_id)
        idx_lines.append(f"- [{title}]({cid_name}.md) — {desc}")

    _write_text(cls_dir / "index.md", render_markdown(None, "\n".join(idx_lines)))


def _build_hub_datasets(bundle_dir: Path, repo_root: Path, catalog_ts: str) -> None:
    ds_dir = bundle_dir / "datasets"
    ds_dir.mkdir(parents=True, exist_ok=True)

    dataset_specs = [
        {
            "slug": "capas-descubiertas",
            "res_name": "capas_descubiertas",
            "title": "Capas Descubiertas en Geoservidores",
            "description": "Registro maestro de capas WMS/WFS descubiertas en los geoservidores monitoreados de Bolivia.",
            "repo_rel": "descubrir/capas.csv",
            "fields": [
                {"name": "geoserver", "type": "string", "description": "Clave del geoservidor en directorio.json."},
                {"name": "nombre", "type": "string", "description": "Nombre técnico de la capa OGC (workspace:capa)."},
                {"name": "titulo", "type": "string", "description": "Título declarado por el servicio."},
                {"name": "descripcion", "type": "string", "description": "Resumen o abstract de la capa."},
                {"name": "epsg", "type": "string", "description": "Código EPSG declarado en GetCapabilities."},
                {"name": "min_x", "type": "number", "description": "Coordenada mínima X del bounding box."},
                {"name": "max_x", "type": "number", "description": "Coordenada máxima X del bounding box."},
                {"name": "min_y", "type": "number", "description": "Coordenada mínima Y del bounding box."},
                {"name": "max_y", "type": "number", "description": "Coordenada máxima Y del bounding box."},
                {"name": "wms", "type": "boolean", "description": "Disponibilidad en WMS."},
                {"name": "wfs", "type": "boolean", "description": "Disponibilidad en WFS."},
                {"name": "fecha_encontrado", "type": "date", "description": "Fecha de primer descubrimiento."},
                {"name": "fecha_removido", "type": "date", "description": "Fecha en que dejó de aparecer en el servicio."},
            ],
        },
        {
            "slug": "datasets-evaluados",
            "res_name": "datasets_evaluados",
            "title": "Datasets Evaluados para Archivado",
            "description": "Estado de evaluación, disponibilidad WFS, conteo de errores y prioridad de archivado por capa.",
            "repo_rel": "evaluar/datasets.csv",
            "fields": [
                {"name": "geoserver", "type": "string", "description": "Clave del geoservidor."},
                {"name": "nombre", "type": "string", "description": "Nombre técnico de la capa OGC."},
                {"name": "descripcion", "type": "string", "description": "Descripción de la capa."},
                {"name": "wfs_activo", "type": "boolean", "description": "Si la capa respondió por WFS."},
                {"name": "fallas_wfs_90d", "type": "integer", "description": "Fallas WFS acumuladas en los últimos 90 días."},
                {"name": "bbox_area", "type": "number", "description": "Área aproximada del bounding box."},
                {"name": "n_features", "type": "integer", "description": "Número estimado de entidades vectoriales."},
                {"name": "bytes_estimados", "type": "integer", "description": "Tamaño estimado en bytes."},
                {"name": "geometria_valida", "type": "boolean", "description": "Indicador de validez geométrica."},
                {"name": "errores_evaluar", "type": "integer", "description": "Intentos fallidos de evaluación."},
                {"name": "errores_archivar", "type": "integer", "description": "Intentos fallidos de archivado."},
                {"name": "archivado", "type": "boolean", "description": "Indica si ya existe un paquete archivado."},
                {"name": "fecha_ultima_evaluacion", "type": "date", "description": "Fecha de la última evaluación."},
                {"name": "fecha_ultimo_archivo_intento", "type": "date", "description": "Fecha del último intento de archivado."},
                {"name": "fecha_archivado", "type": "date", "description": "Fecha efectiva de archivado."},
            ],
        },
        {
            "slug": "paquetes-archivados",
            "res_name": "paquetes_archivados",
            "title": "Paquetes Vectoriales Archivados en Archive.org",
            "description": "Índice completo de datasets vectoriales archivados en Archive.org con tamaños, hash y estado de normalización.",
            "repo_rel": "archivar/paquetes.csv",
            "fields": [
                {"name": "geoserver", "type": "string", "description": "Clave del geoservidor proveedor."},
                {"name": "nombre", "type": "string", "description": "Nombre técnico de la capa OGC."},
                {"name": "titulo", "type": "string", "description": "Título del dataset."},
                {"name": "descripcion", "type": "string", "description": "Descripción del dataset."},
                {"name": "fecha_archivado", "type": "date", "description": "Fecha en que se archivó la capa."},
                {"name": "archive_item", "type": "string", "description": "Identificador del ítem en Archive.org."},
                {"name": "epsg", "type": "integer", "description": "Código EPSG de la capa."},
                {"name": "bbox_area", "type": "number", "description": "Área aproximada del bounding box."},
                {"name": "n_features", "type": "integer", "description": "Cantidad de entidades vectoriales."},
                {"name": "bytes_geojson", "type": "integer", "description": "Tamaño en bytes del archivo GeoJSON."},
                {"name": "bytes_geoparquet", "type": "integer", "description": "Tamaño en bytes del archivo GeoParquet."},
                {"name": "tiene_legend_png", "type": "boolean", "description": "Indica si posee leyenda PNG."},
                {"name": "tiene_map_png", "type": "boolean", "description": "Indica si posee vista previa de mapa PNG."},
                {"name": "tiene_sample_json", "type": "boolean", "description": "Indica si posee muestra JSON."},
                {"name": "normalizado", "type": "boolean", "description": "Indica si fue normalizado a GeoParquet en EPSG:4326."},
                {"name": "hash", "type": "string", "description": "Hash de contenido de la capa."},
                {"name": "bytes_pmtiles", "type": "integer", "description": "Tamaño en bytes del archivo PMTiles."},
            ],
        },
        {
            "slug": "catalogo-geobolivia-2021",
            "res_name": "catalogo_geobolivia_2021",
            "title": "Catálogo Histórico GeoBolivia 2021",
            "description": "Índice de las 1.247 capas históricas rescatadas de GeoBolivia en abril de 2021 y preservadas en Archive.org.",
            "repo_rel": "archivar/geobolivia_2021/catalogo.csv",
            "fields": [
                {"name": "coleccion", "type": "string", "description": "Identificador de colección histórica."},
                {"name": "geoserver", "type": "string", "description": "Identificador lógico del servidor origen."},
                {"name": "fuente", "type": "string", "description": "Nombre de la fuente histórica."},
                {"name": "nombre", "type": "string", "description": "Nombre original de la capa."},
                {"name": "titulo", "type": "string", "description": "Título de la capa histórica."},
                {"name": "descripcion", "type": "string", "description": "Descripción original de la capa."},
                {"name": "fecha_archivado", "type": "date", "description": "Fecha de archivado histórico."},
                {"name": "archive_item", "type": "string", "description": "Identificador del ítem en Archive.org."},
                {"name": "size_bytes", "type": "integer", "description": "Tamaño del archivo GeoJSON en bytes."},
                {"name": "geojson_url", "type": "string", "description": "URL directa de descarga GeoJSON en Archive.org."},
                {"name": "geoparquet_url", "type": "string", "description": "URL directa de descarga GeoParquet si existe."},
                {"name": "tiene_map_png", "type": "boolean", "description": "Indica si dispone de mapa PNG."},
                {"name": "tiene_sample_json", "type": "boolean", "description": "Indica si dispone de muestra JSON."},
            ],
        },
    ]

    dp_resources = []
    sizes_by_slug: dict[str, int] = {}
    for spec in dataset_specs:
        local_csv = repo_root / spec["repo_rel"]
        size_b = local_csv.stat().st_size if local_csv.is_file() else DEFAULT_MAX_BYTES_HINT
        sizes_by_slug[spec["slug"]] = max(size_b, 1)
        dp_resources.append(
            {
                "name": spec["res_name"],
                "type": "table",
                "path": _raw_repo_url(spec["repo_rel"]),
                "format": "csv",
                "mediatype": "text/csv",
                "bytes": size_b,
                "schema": {"fields": spec["fields"]},
            }
        )

    dp_doc = {
        "$schema": "https://datapackage.org/profiles/2.0/datapackage.json",
        "name": "geodatos_bolivia_indices",
        "title": "Índices tabulares del repositorio geodatos de Bolivia",
        "resources": dp_resources,
    }
    dp_bytes = _write_json(ds_dir / "datapackage.json", dp_doc)
    dp_sha = _sha256_bytes(dp_bytes)

    idx_lines = ["# Datasets índice del repositorio", ""]
    for spec in dataset_specs:
        slug = spec["slug"]
        concept_id = f"datasets/{slug}"
        raw_url = _raw_repo_url(spec["repo_rel"])
        size_b = sizes_by_slug[slug]
        sources = [
            {
                "id": "dp-indices",
                "resource": "/datasets/datapackage.json",
                "title": "Data Package de índices tabulares de geodatos",
            },
            {
                "id": "csv-repo",
                "resource": raw_url,
                "title": f"Archivo CSV en repositorio ({spec['repo_rel']})",
            },
        ]
        fm = {
            "type": "Dataset",
            "title": spec["title"],
            "description": spec["description"],
            "tags": ["dataset", "indice", "geodatos", "bolivia", "TLP:CLEAR"],
            "sources": sources,
            "generated": {"by": GENERATOR_ACTOR, "at": catalog_ts},
            "x-odkn": {
                "class": "data",
                "metadata": [
                    {
                        "standard": "datapackage/2.0",
                        "path": "/datasets/datapackage.json",
                        "sha256": dp_sha,
                        "format": "application/json",
                    }
                ],
                "contracts": [
                    {
                        "standard": "tableschema/datapackage",
                        "path": "/datasets/datapackage.json",
                        "sha256": dp_sha,
                        "format": "application/json",
                    }
                ],
                "distributions": [
                    {
                        "ref": raw_url,
                        "media_type": "text/csv",
                        "format": "csv",
                        "byte_size": size_b,
                    }
                ],
                "relations": [
                    {"predicate": "dct:spatial", "ref": "wikidata:Q750"},
                    {"predicate": "dcat:theme", "path": "/concepts/datos-geograficos-bolivia.md"},
                ],
            },
        }
        body = "\n".join(
            [
                f"# {spec['title']}",
                "",
                f"{spec['description']}[^csv-repo]",
                "",
                f"El esquema físico de sus {len(spec['fields'])} columnas reside en `/datasets/datapackage.json` bajo el recurso `{spec['res_name']}`.[^dp-indices]",
                "",
                f"- **Ubicación en repositorio:** `{spec['repo_rel']}`",
                f"- **Tamaño actual:** {size_b:,} bytes",
                "",
                _render_footnotes(sources),
            ]
        )
        _write_text(ds_dir / f"{slug}.md", render_markdown(fm, body))
        _write_access(
            bundle_dir,
            concept_id,
            [
                {
                    "id": "csv-github",
                    "access_kind": "tabular-descriptor",
                    "distribution_ref": raw_url,
                    "contract_ref": "datasets/datapackage.json",
                    "connector_id": "duckdb-tabular",
                    "capabilities": ["column-projection"],
                    "max_bytes_hint": size_b,
                }
            ],
        )
        _write_policy(bundle_dir, concept_id)
        idx_lines.append(f"- [{spec['title']}]({slug}.md) — `{spec['repo_rel']}`")

    _write_text(ds_dir / "index.md", render_markdown(None, "\n".join(idx_lines)))


def _build_hub_concepts(bundle_dir: Path, catalog_ts: str) -> None:
    concepts_dir = bundle_dir / "concepts"
    concepts_dir.mkdir(parents=True, exist_ok=True)

    concepts = [
        {
            "slug": "datos-geograficos-bolivia",
            "title": "Datos Geográficos Abiertos de Bolivia",
            "description": "Dominio temático que agrupa las capas vectoriales públicas descubiertas y archivadas de instituciones bolivianas.",
            "alt_labels": ["geodatos Bolivia", "capas vectoriales Bolivia"],
            "relations": [{"predicate": "dct:spatial", "ref": "wikidata:Q750"}],
            "body": (
                "Reúne los conjuntos de datos vectoriales publicados por entidades públicas, académicas y regionales "
                "de Bolivia, preservados de forma abierta y reproducible en Archive.org y descritos mediante estándares "
                "STAC, Frictionless Data Package y ODKN."
            ),
            "source_url": _raw_repo_url("readme.md"),
            "source_title": "Documentación raíz del repositorio geodatos",
        },
        {
            "slug": "servicios-ogc-bolivia",
            "title": "Servicios OGC (WMS/WFS) de Bolivia",
            "description": "Ecosistema de servidores geoespaciales OGC monitoreados para el descubrimiento y extracción de capas.",
            "alt_labels": ["GeoServers Bolivia", "OWS Bolivia"],
            "relations": [
                {"predicate": "skos:broader", "path": "/concepts/datos-geograficos-bolivia.md"},
                {"predicate": "dct:spatial", "ref": "wikidata:Q750"},
            ],
            "body": (
                "Comprende los endpoints OGC Web Map Service (WMS) y Web Feature Service (WFS) catalogados en "
                "`descubrir/directorio.json`, utilizados como fuente primaria para inventariar capas y descargar "
                "geometrías vectoriales."
            ),
            "source_url": _raw_repo_url("descubrir/directorio.json"),
            "source_title": "Directorio de geoservidores de Bolivia",
        },
        {
            "slug": "geoparquet-bolivia",
            "title": "Distribución GeoParquet Normalizada",
            "description": "Formato columnar nativo en la nube utilizado para almacenar capas vectoriales en EPSG:4326 con columna bbox.",
            "alt_labels": ["GeoParquet", "dataset.geoparquet"],
            "relations": [
                {"predicate": "skos:broader", "path": "/concepts/datos-geograficos-bolivia.md"},
                {"predicate": "skos:related", "path": "/rules/normalizacion-geoparquet.md"},
            ],
            "body": (
                "Cada capa normalizada se almacena como `dataset.geoparquet` en `EPSG:4326` con metadatos GeoParquet y "
                "columna `bbox` para consultas parciales eficientes vía DuckDB o motores espaciales sin descargar el archivo completo."
            ),
            "source_url": _raw_repo_url("archivar/geoparquet.py"),
            "source_title": "Módulo de normalización GeoParquet en geodatos",
        },
        {
            "slug": "teselas-vectoriales-pmtiles",
            "title": "Teselas Vectoriales PMTiles",
            "description": "Archivo único de teselas vectoriales (`dataset.pmtiles`) optimizado para visualización web sin servidor de mapas.",
            "alt_labels": ["PMTiles", "dataset.pmtiles"],
            "relations": [
                {"predicate": "skos:broader", "path": "/concepts/datos-geograficos-bolivia.md"},
                {"predicate": "skos:related", "path": "/rules/generacion-pmtiles.md"},
            ],
            "body": (
                "Formato de archivo único que permite lectura por rangos HTTP directamente desde Archive.org para "
                "visualizar capas vectoriales grandes en navegadores web."
            ),
            "source_url": _raw_repo_url("archivar/pmtiles.py"),
            "source_title": "Módulo de generación PMTiles en geodatos",
        },
        {
            "slug": "catalogo-stac-bolivia",
            "title": "Catálogo STAC de Bolivia",
            "description": "Jerarquía estática STAC 1.1.0 que describe fuentes y colecciones vectoriales archivadas.",
            "alt_labels": ["STAC 1.1.0", "catalog.json"],
            "relations": [
                {"predicate": "skos:broader", "path": "/concepts/datos-geograficos-bolivia.md"},
                {"predicate": "skos:related", "path": "/concepts/geoparquet-bolivia.md"},
            ],
            "body": (
                "El repositorio publica un catálogo raíz `archivar/catalog.json`, un catálogo por proveedor y una "
                "colección STAC (`collection.json`) por cada capa perfilada con enlaces a GeoParquet, Data Package y PMTiles."
            ),
            "source_url": _raw_repo_url("archivar/stac.py"),
            "source_title": "Módulo generador del catálogo STAC",
        },
        {
            "slug": "archivo-archive-org",
            "title": "Preservación en Archive.org",
            "description": "Estrategia de preservación a largo plazo de datos vectoriales en ítems públicos de Internet Archive.",
            "alt_labels": ["Internet Archive", "archive_item"],
            "relations": [
                {"predicate": "skos:broader", "path": "/concepts/datos-geograficos-bolivia.md"},
                {"predicate": "skos:related", "path": "/datasets/paquetes-archivados.md"},
            ],
            "body": (
                "Los artefactos pesados (`dataset.geoparquet`, `dataset.geojson`, `dataset.pmtiles`) se preservan en "
                "ítems públicos de Archive.org mientras el repositorio Git mantiene metadatos livianos, esquemas y "
                "bundles ODKN verificables."
            ),
            "source_url": _raw_repo_url("archivar/README.md"),
            "source_title": "Documentación del módulo de archivado",
        },
    ]

    idx_lines = ["# Conceptos del dominio", ""]
    for item in concepts:
        slug = item["slug"]
        concept_id = f"concepts/{slug}"
        sources = [
            {
                "id": "fuente-repo",
                "resource": item["source_url"],
                "title": item["source_title"],
            }
        ]
        fm = {
            "type": "Concept",
            "title": item["title"],
            "description": item["description"],
            "tags": ["concept", "geodatos", "bolivia", "TLP:CLEAR"],
            "sources": sources,
            "generated": {"by": GENERATOR_ACTOR, "at": catalog_ts},
            "x-odkn": {
                "class": "generic",
                "labels": {
                    "pref_label": {"es": item["title"]},
                    "alt_label": item["alt_labels"],
                },
                "relations": item["relations"],
            },
        }
        body = "\n".join(
            [
                f"# {item['title']}",
                "",
                f"{item['body']}[^fuente-repo]",
                "",
                _render_footnotes(sources),
            ]
        )
        _write_text(concepts_dir / f"{slug}.md", render_markdown(fm, body))
        _write_policy(bundle_dir, concept_id)
        idx_lines.append(f"- [{item['title']}]({slug}.md) — {item['description']}")

    _write_text(concepts_dir / "index.md", render_markdown(None, "\n".join(idx_lines)))


def _build_hub_rules(bundle_dir: Path, blacklist: list[str], catalog_ts: str) -> None:
    rules_dir = bundle_dir / "rules"
    rules_dir.mkdir(parents=True, exist_ok=True)
    bl_text = ", ".join(f"`{b}`" for b in blacklist) if blacklist else "(ninguno)"

    rules = [
        {
            "slug": "inferencia-crs-bolivia",
            "title": "Regla de Inferencia de CRS para Bolivia",
            "description": "Criterios geométricos para inferir y validar el sistema de referencia espacial contra el territorio boliviano.",
            "source_url": _raw_repo_url("archivar/crs.py"),
            "source_title": "Implementación de inferencia de CRS (archivar/crs.py)",
            "relations": [
                {"predicate": "skos:related", "path": "/classifications/sistemas_referencia_bolivia.md"},
                {"predicate": "dct:spatial", "ref": "wikidata:Q750"},
            ],
            "body": (
                "Cuando una capa carece de CRS válido o declara `EPSG:4326` con coordenadas métricas, el pipeline "
                "evalúa candidatos (`EPSG:4326`, `EPSG:32719`, `EPSG:32720`, `EPSG:32721`, `EPSG:3857`) comprobando "
                "la intersección espacial con el límite oficial de Bolivia (`archivar/limite_bolivia.geojson`). "
                "Si ningún candidato coincide de forma consistente, la capa se registra como omitida por motivo `crs`."
            ),
        },
        {
            "slug": "normalizacion-geoparquet",
            "title": "Regla de Normalización a GeoParquet",
            "description": "Requisitos para convertir capas archivadas a GeoParquet en EPSG:4326 con columna bbox y perfil Data Package.",
            "source_url": _raw_repo_url("archivar/normalizar.py"),
            "source_title": "Pipeline de normalización (archivar/normalizar.py)",
            "relations": [
                {"predicate": "skos:related", "path": "/concepts/geoparquet-bolivia.md"},
                {"predicate": "skos:related", "path": "/classifications/motivos_omision_normalizacion.md"},
            ],
            "body": (
                "Toda capa elegible se reproyecta a `EPSG:4326`, añade columna estructural `bbox`, genera su perfil "
                "determinista `datapackage.json` y colección STAC `collection.json`, y actualiza `archivar/paquetes.csv` "
                "marcando `normalizado=True`. Las omisiones se registran con causa tipificada en `archivar/normalizar_omitidos.csv`."
            ),
        },
        {
            "slug": "generacion-pmtiles",
            "title": "Regla de Generación de Teselas PMTiles",
            "description": "Criterios para compilar teselas vectoriales PMTiles a partir de capas GeoParquet normalizadas.",
            "source_url": _raw_repo_url("archivar/pmtiles.py"),
            "source_title": "Módulo generador PMTiles (archivar/pmtiles.py)",
            "relations": [
                {"predicate": "skos:related", "path": "/concepts/teselas-vectoriales-pmtiles.md"},
                {"predicate": "skos:related", "path": "/classifications/motivos_omision_normalizacion.md"},
            ],
            "body": (
                "Tras normalizar `dataset.geoparquet`, se genera `dataset.pmtiles` para previsualización web sin "
                "servidor intermedio, se sube al ítem de Archive.org y se registra `bytes_pmtiles` en `archivar/paquetes.csv` "
                "y como activo `visual` en `collection.json`."
            ),
        },
        {
            "slug": "priorizacion-archivado",
            "title": "Regla de Priorización de Archivado",
            "description": "Orden de selección de capas evaluadas para descarga WFS y archivado en Archive.org.",
            "source_url": _raw_repo_url("evaluar/actualizar.py"),
            "source_title": "Evaluador de capas (evaluar/actualizar.py)",
            "relations": [
                {"predicate": "skos:related", "path": "/datasets/datasets-evaluados.md"},
                {"predicate": "skos:related", "path": "/datasets/paquetes-archivados.md"},
            ],
            "body": (
                "El archivador consulta `evaluar/datasets.csv` priorizando capas con WFS activo, geometría válida, "
                "bajo conteo de errores acumulados y menor tamaño estimado, respetando límites por ejecución para "
                "operar de forma incremental en GitHub Actions."
            ),
        },
        {
            "slug": "exclusion-fuentes-blacklist",
            "title": "Regla de Exclusión de Fuentes (Blacklist)",
            "description": "Lista explícita de geoservidores excluidos del archivado automatizado.",
            "source_url": _raw_repo_url("archivar/blacklist.json"),
            "source_title": "Lista de exclusión de geoservidores (archivar/blacklist.json)",
            "relations": [
                {"predicate": "skos:related", "path": "/classifications/geoservidores_bolivia.md"},
            ],
            "body": (
                f"Los geoservidores declarados en `archivar/blacklist.json` ({bl_text}) se excluyen automáticamente "
                "del proceso de archivado aunque figuren en el inventario histórico de descubrimiento."
            ),
        },
        {
            "slug": "deshabilitacion-servicios-fallidos",
            "title": "Regla de Deshabilitación de Servicios Fallidos",
            "description": "Criterio operativo para marcar inactivos servicios WFS/WMS tras fallas reiteradas.",
            "source_url": _raw_repo_url("descubrir/actualizar.py"),
            "source_title": "Monitor de descubrimiento de geoservidores (descubrir/actualizar.py)",
            "relations": [
                {"predicate": "skos:related", "path": "/concepts/servicios-ogc-bolivia.md"},
                {"predicate": "skos:related", "path": "/datasets/datasets-evaluados.md"},
            ],
            "body": (
                "El seguimiento de `fallas_wfs_90d` en `evaluar/datasets.csv` y los estados `wms`/`wfs` en "
                "`descubrir/directorio.json` permiten omitir temporalmente endpoints caídos o inestables sin perder "
                "el archivo histórico ya preservado en Archive.org."
            ),
        },
    ]

    idx_lines = ["# Reglas de curación y operación", ""]
    for item in rules:
        slug = item["slug"]
        concept_id = f"rules/{slug}"
        sources = [
            {
                "id": "codigo-regla",
                "resource": item["source_url"],
                "title": item["source_title"],
            }
        ]
        fm = {
            "type": "Rule",
            "title": item["title"],
            "description": item["description"],
            "tags": ["rule", "geodatos", "bolivia", "TLP:CLEAR"],
            "sources": sources,
            "generated": {"by": GENERATOR_ACTOR, "at": catalog_ts},
            "x-odkn": {
                "class": "generic",
                "relations": item["relations"],
            },
        }
        body = "\n".join(
            [
                f"# {item['title']}",
                "",
                f"{item['body']}[^codigo-regla]",
                "",
                _render_footnotes(sources),
            ]
        )
        _write_text(rules_dir / f"{slug}.md", render_markdown(fm, body))
        _write_policy(bundle_dir, concept_id)
        idx_lines.append(f"- [{item['title']}]({slug}.md) — {item['description']}")

    _write_text(rules_dir / "index.md", render_markdown(None, "\n".join(idx_lines)))


def _build_hub_variables(bundle_dir: Path, catalog_ts: str) -> None:
    vars_dir = bundle_dir / "variables"
    vars_dir.mkdir(parents=True, exist_ok=True)

    variables = [
        {
            "slug": "geoserver",
            "title": "Clave de Geoservidor (`geoserver`)",
            "description": "Identificador lógico del servidor geográfico proveedor en los índices tabulares de geodatos.",
            "resource": "/datasets/datapackage.json#paquetes_archivados/geoserver",
            "relations": [
                {"predicate": "dct:conformsTo", "path": "/classifications/geoservidores_bolivia.md"},
                {"predicate": "skos:exactMatch", "path": "/classifications/geoservidores_bolivia.md"},
            ],
            "extra_source": {
                "id": "clasificador",
                "resource": "/classifications/geoservidores_bolivia.md",
                "title": "Clasificador de Geoservidores de Bolivia",
            },
            "body": (
                "Identifica al geoservidor institucional origen en [Paquetes Vectoriales Archivados](../datasets/paquetes-archivados.md)[^contrato]. "
                "Su dominio de valores válidos se rige por [Clasificador de Geoservidores de Bolivia](../classifications/geoservidores_bolivia.md).[^clasificador]"
            ),
        },
        {
            "slug": "epsg",
            "title": "Código EPSG (`epsg`)",
            "description": "Código numérico del sistema de referencia de coordenadas asociado a una capa vectorial.",
            "resource": "/datasets/datapackage.json#paquetes_archivados/epsg",
            "relations": [
                {"predicate": "dct:conformsTo", "path": "/classifications/sistemas_referencia_bolivia.md"},
                {"predicate": "skos:exactMatch", "path": "/classifications/sistemas_referencia_bolivia.md"},
            ],
            "extra_source": {
                "id": "clasificador",
                "resource": "/classifications/sistemas_referencia_bolivia.md",
                "title": "Sistemas de Referencia Espacial de Bolivia (EPSG)",
            },
            "body": (
                "Registra el sistema de referencia espacial de cada capa en [Paquetes Vectoriales Archivados](../datasets/paquetes-archivados.md)[^contrato]. "
                "Los códigos esperados para Bolivia se documentan en [Sistemas de Referencia Espacial de Bolivia](../classifications/sistemas_referencia_bolivia.md).[^clasificador]"
            ),
        },
        {
            "slug": "archive_item",
            "title": "Identificador de Ítem en Archive.org (`archive_item`)",
            "description": "Identificador único del ítem en Internet Archive donde se preservan los archivos de la capa.",
            "resource": "/datasets/datapackage.json#paquetes_archivados/archive_item",
            "relations": [
                {"predicate": "skos:related", "path": "/concepts/archivo-archive-org.md"},
            ],
            "extra_source": {
                "id": "concepto-archivo",
                "resource": "/concepts/archivo-archive-org.md",
                "title": "Preservación en Archive.org",
            },
            "body": (
                "Vincula cada fila de [Paquetes Vectoriales Archivados](../datasets/paquetes-archivados.md)[^contrato] con "
                "su URL pública `https://archive.org/details/<archive_item>` descrita en [Preservación en Archive.org](../concepts/archivo-archive-org.md).[^concepto-archivo]"
            ),
        },
        {
            "slug": "normalizado",
            "title": "Indicador de Normalización (`normalizado`)",
            "description": "Bandera booleana que indica si el paquete cuenta con GeoParquet normalizado en EPSG:4326 y perfil Data Package.",
            "resource": "/datasets/datapackage.json#paquetes_archivados/normalizado",
            "relations": [
                {"predicate": "dct:conformsTo", "path": "/classifications/motivos_omision_normalizacion.md"},
                {"predicate": "skos:related", "path": "/rules/normalizacion-geoparquet.md"},
            ],
            "extra_source": {
                "id": "regla-norm",
                "resource": "/rules/normalizacion-geoparquet.md",
                "title": "Regla de Normalización a GeoParquet",
            },
            "body": (
                "Indica en [Paquetes Vectoriales Archivados](../datasets/paquetes-archivados.md)[^contrato] si la capa "
                "completó la [Regla de Normalización a GeoParquet](../rules/normalizacion-geoparquet.md).[^regla-norm] "
                "Cuando es falso, el motivo se registra conforme a [Motivos de Omisión en Normalización](../classifications/motivos_omision_normalizacion.md)."
            ),
        },
    ]

    idx_lines = ["# Variables semánticas (Contract-First)", ""]
    for item in variables:
        slug = item["slug"]
        concept_id = f"variables/{slug}"
        sources = [
            {
                "id": "contrato",
                "resource": "/datasets/datapackage.json",
                "title": "Data Package de índices tabulares de geodatos",
            },
            item["extra_source"],
        ]
        fm = {
            "type": "Variable",
            "title": item["title"],
            "description": item["description"],
            "resource": item["resource"],
            "tags": ["variable", "contract-first", "geodatos", "TLP:CLEAR"],
            "sources": sources,
            "generated": {"by": GENERATOR_ACTOR, "at": catalog_ts},
            "x-odkn": {
                "class": "generic",
                "relations": item["relations"],
            },
        }
        body = "\n".join(
            [
                f"# {item['title']}",
                "",
                item["body"],
                "",
                f"El tipo físico de la columna reside únicamente en `{item['resource']}`.",
                "",
                _render_footnotes(sources),
            ]
        )
        _write_text(vars_dir / f"{slug}.md", render_markdown(fm, body))
        _write_policy(bundle_dir, concept_id)
        idx_lines.append(f"- [{item['title']}]({slug}.md) — `{item['resource']}`")

    idx_lines.append("")
    idx_lines.extend(_render_hub_schema_index_lines(bundle_dir, variables))
    _write_text(vars_dir / "index.md", render_markdown(None, "\n".join(idx_lines)))


_SCHEMA_INDEX_PREDICATES = ("dct:conformsTo", "skos:exactMatch", "skos:closeMatch")


def _render_hub_schema_index_lines(bundle_dir: Path, variables: list[dict[str, Any]]) -> list[str]:
    """Genera la sección `## Schema Index` compatible byte a byte con `odkn schema-index --check`."""
    var_map: dict[tuple[str, str], tuple[str, list[str]]] = {}
    for item in variables:
        res_uri = str(item.get("resource") or "")
        if "#" not in res_uri:
            continue
        frag = res_uri.split("#", 1)[1]
        if "/" not in frag:
            continue
        res_name, col_name = frag.split("/", 1)
        rels: list[str] = []
        for rel in item.get("relations") or []:
            pred = str(rel.get("predicate") or "")
            if pred not in _SCHEMA_INDEX_PREDICATES:
                continue
            target = str(rel.get("path") or rel.get("ref") or "")
            if target:
                rels.append(f"`{pred}` -> `{target}`")
        rels.sort()
        var_map[(res_name, col_name)] = (f"{item['slug']}.md", rels)

    fields: list[tuple[str, str, str]] = []
    for dp_rel in ("classifications/datapackage.json", "datasets/datapackage.json"):
        dp_path = bundle_dir / dp_rel
        if not dp_path.is_file():
            continue
        dp_data = json.loads(dp_path.read_text(encoding="utf-8"))
        for resource in dp_data.get("resources") or []:
            res_name = str(resource.get("name") or "")
            schema = resource.get("schema") or {}
            for field in schema.get("fields") or []:
                col_name = str(field.get("name") or "")
                col_type = str(field.get("type") or "any")
                col_fmt = str(field.get("format") or "")
                type_str = col_type if not col_fmt or col_fmt == col_type else f"{col_type} ({col_fmt})"
                if res_name and col_name:
                    fields.append((res_name, col_name, type_str))

    fields.sort(key=lambda row: (row[0], row[1]))
    lines = [
        "## Schema Index",
        "",
        "> _Unsigned derived view synthesized from local data contract._",
        "",
        "| Resource | Column | Type | Local Variable | Relation |",
        "| :--- | :--- | :--- | :--- | :--- |",
    ]
    for res_name, col_name, type_str in fields:
        binding = var_map.get((res_name, col_name))
        if binding is not None:
            fname, rels = binding
            var_cell = f"[{fname}]({fname})"
            rel_cell = "; ".join(rels) if rels else "—"
        else:
            var_cell = "—"
            rel_cell = "—"
        lines.append(f"| `{res_name}` | `{col_name}` | `{type_str}` | {var_cell} | {rel_cell} |")
    return lines


def _build_hub_computations(bundle_dir: Path, catalog_ts: str) -> None:
    comp_dir = bundle_dir / "computations"
    comp_dir.mkdir(parents=True, exist_ok=True)

    computations = [
        {
            "slug": "cobertura-archivado-por-fuente",
            "title": "Cobertura de Archivado y Normalización por Geoservidor",
            "description": "Consulta DuckDB que calcula capas descubiertas, paquetes archivados y tasa de normalización GeoParquet por geoservidor.",
            "parameters": [
                {
                    "name": "min_paquetes",
                    "type": "integer",
                    "description": "Mínimo de paquetes archivados para incluir un geoservidor en el reporte.",
                }
            ],
            "sources": [
                {
                    "id": "ds-capas",
                    "resource": "/datasets/capas-descubiertas.md",
                    "title": "Capas Descubiertas en Geoservidores",
                },
                {
                    "id": "ds-paquetes",
                    "resource": "/datasets/paquetes-archivados.md",
                    "title": "Paquetes Vectoriales Archivados en Archive.org",
                },
            ],
            "lineage": [
                {"relation": "prov:used", "path": "/datasets/capas-descubiertas.md"},
                {"relation": "prov:used", "path": "/datasets/paquetes-archivados.md"},
            ],
            "prose": (
                "Combina [Capas Descubiertas](../datasets/capas-descubiertas.md)[^ds-capas] con "
                "[Paquetes Vectoriales Archivados](../datasets/paquetes-archivados.md)[^ds-paquetes] para medir "
                "la cobertura de preservación y normalización por proveedor."
            ),
            "sql": """WITH descubiertas AS (
  SELECT geoserver, COUNT(*) AS capas_descubiertas
  FROM read_csv_auto('descubrir/capas.csv')
  GROUP BY geoserver
),
archivadas AS (
  SELECT
    geoserver,
    COUNT(*) AS paquetes_archivados,
    SUM(CASE WHEN lower(CAST(normalizado AS VARCHAR)) = 'true' THEN 1 ELSE 0 END) AS paquetes_normalizados,
    SUM(CASE WHEN bytes_pmtiles IS NOT NULL AND CAST(bytes_pmtiles AS BIGINT) > 0 THEN 1 ELSE 0 END) AS paquetes_pmtiles
  FROM read_csv_auto('archivar/paquetes.csv')
  GROUP BY geoserver
)
SELECT
  a.geoserver,
  COALESCE(d.capas_descubiertas, 0) AS capas_descubiertas,
  a.paquetes_archivados,
  a.paquetes_normalizados,
  a.paquetes_pmtiles,
  ROUND(100.0 * a.paquetes_normalizados / NULLIF(a.paquetes_archivados, 0), 2) AS pct_normalizado
FROM archivadas AS a
LEFT JOIN descubiertas AS d ON d.geoserver = a.geoserver
WHERE a.paquetes_archivados >= :min_paquetes
ORDER BY a.paquetes_archivados DESC, a.geoserver ASC;""",
        },
        {
            "slug": "resumen-omisiones-normalizacion",
            "title": "Resumen de Omisiones de Normalización por Motivo y Fuente",
            "description": "Consulta DuckDB que agrupa las omisiones de normalización registradas según el clasificador de motivos.",
            "parameters": [
                {
                    "name": "tipo_motivo",
                    "type": "string",
                    "description": "Filtro opcional de motivo ('crs', 'geometria', 'pmtiles' o '' para todos).",
                }
            ],
            "sources": [
                {
                    "id": "cls-motivos",
                    "resource": "/classifications/motivos_omision_normalizacion.md",
                    "title": "Motivos de Omisión en Normalización",
                },
                {
                    "id": "omitidos-csv",
                    "resource": _raw_repo_url("archivar/normalizar_omitidos.csv"),
                    "title": "Registro de omisiones de normalización",
                },
            ],
            "lineage": [
                {"relation": "prov:used", "path": "/classifications/motivos_omision_normalizacion.md"},
            ],
            "prose": (
                "Cruza `archivar/normalizar_omitidos.csv`[^omitidos-csv] con el clasificador "
                "[Motivos de Omisión en Normalización](../classifications/motivos_omision_normalizacion.md)[^cls-motivos] "
                "para diagnosticar cuellos de botella por geoservidor."
            ),
            "sql": """SELECT
  o.geoserver,
  o.tipo AS codigo_motivo,
  m.label AS descripcion_motivo,
  COUNT(*) AS capas_omitidas,
  MAX(o.fecha) AS ultima_fecha
FROM read_csv_auto('archivar/normalizar_omitidos.csv') AS o
LEFT JOIN read_csv_auto('bundles/catalogo/classifications/motivos_omision_normalizacion.csv') AS m
  ON m.code = o.tipo
WHERE :tipo_motivo = '' OR o.tipo = :tipo_motivo
GROUP BY 1, 2, 3
ORDER BY capas_omitidas DESC, o.geoserver ASC;""",
        },
    ]

    idx_lines = ["# Computaciones reproducibles (DuckDB)", ""]
    for item in computations:
        slug = item["slug"]
        concept_id = f"computations/{slug}"
        fm = {
            "type": "Attested Computation",
            "title": item["title"],
            "description": item["description"],
            "runtime": "duckdb/1.5",
            "parameters": item["parameters"],
            "tags": ["computation", "duckdb", "geodatos", "TLP:CLEAR"],
            "sources": item["sources"],
            "generated": {"by": GENERATOR_ACTOR, "at": catalog_ts},
            "x-odkn": {
                "class": "computation",
                "lineage": item["lineage"],
            },
        }
        body = "\n".join(
            [
                f"# {item['title']}",
                "",
                item["prose"],
                "",
                "# Computation",
                "",
                "```sql",
                item["sql"],
                "```",
                "",
                _render_footnotes(item["sources"]),
            ]
        )
        _write_text(comp_dir / f"{slug}.md", render_markdown(fm, body))
        _write_policy(bundle_dir, concept_id)
        idx_lines.append(f"- [{item['title']}]({slug}.md) — {item['description']}")

    _write_text(comp_dir / "index.md", render_markdown(None, "\n".join(idx_lines)))


def construir_catalogo_hub(
    bundles_meta: list[dict[str, Any]],
    repo_root: Path = REPO_ROOT,
    bundles_dir: Path = BUNDLES_DIR,
) -> Path:
    """Construye el bundle hub federado ``bundles/catalogo/``."""
    hub_dir = bundles_dir / "catalogo"
    _reset_dir(hub_dir)
    _write_text(hub_dir / ".gitattributes", GITATTRIBUTES_CONTENT)

    directorio = _load_directorio(repo_root)
    _, max_day = _load_paquetes_index(repo_root)
    catalog_ts = format_rfc3339_date(max_day)
    blacklist = _load_blacklist(repo_root)

    sibling_bundles = sorted(
        [b for b in bundles_meta if b.get("id") != "catalogo"],
        key=lambda b: b["id"],
    )
    bundles_by_src: dict[str, list[dict[str, Any]]] = {}
    for b in sibling_bundles:
        s = b.get("geoserver_slug") or slugify_id(b.get("geoserver") or b["id"])
        bundles_by_src.setdefault(s, []).append(b)

    pub_dir = repo_root / "archivar" / "publicados"
    published_slugs = {p.name for p in pub_dir.iterdir() if p.is_dir()} if pub_dir.is_dir() else set()
    total_datasets = sum(int(b.get("dataset_count") or 0) for b in sibling_bundles)

    # 1. Clasificaciones (deben ir antes de services para asegurar consistencia con geoservidores_bolivia.csv)
    _build_hub_classifications(hub_dir, directorio, bundles_by_src, published_slugs, catalog_ts)

    # 2. Servicios OGC (todos los 52 del directorio)
    srv_dir = hub_dir / "services"
    srv_dir.mkdir(parents=True, exist_ok=True)
    srv_index_lines = [
        f"# Servicios OGC de Bolivia ({len(directorio)})",
        "",
    ]
    for entry in sorted(directorio, key=lambda d: slugify_id(d.get("nombre") or "")):
        nombre = str(entry.get("nombre") or "").strip()
        if not nombre:
            continue
        slug = slugify_id(nombre)
        desc = sanitize_inline(entry.get("descripcion") or nombre)
        sb = bundles_by_src.get(slug, [])
        ds_count = sum(int(b.get("dataset_count") or 0) for b in sb)
        has_stac = (pub_dir / slug / "catalog.json").is_file()
        _build_service_artifacts(
            hub_dir,
            src_slug=slug,
            geoserver_name=nombre,
            descripcion=desc,
            ows=str(entry.get("ows") or "").strip(),
            wms=bool(entry.get("wms", False)),
            wfs=bool(entry.get("wfs", False)),
            has_stac_catalog=has_stac,
            timestamp_rfc3339=catalog_ts,
            in_hub=True,
            sibling_bundle_ids=[b["id"] for b in sb],
            dataset_count=ds_count,
        )
        srv_index_lines.append(f"- [{desc} (`{nombre}`)]({slug}.md) — {ds_count} datasets archivados")
    _write_text(srv_dir / "index.md", render_markdown(None, "\n".join(srv_index_lines)))

    # 3. Conceptos, Reglas, Datasets índice, Variables y Computaciones
    _build_hub_concepts(hub_dir, catalog_ts)
    _build_hub_rules(hub_dir, blacklist, catalog_ts)
    _build_hub_datasets(hub_dir, repo_root, catalog_ts)
    _build_hub_variables(hub_dir, catalog_ts)
    _build_hub_computations(hub_dir, catalog_ts)

    # 4. index.md raíz del hub
    root_fm: dict[str, Any] = {
        "okf_version": "0.3",
        "title": "Catálogo Federado de Datos Geográficos de Bolivia (ODKN)",
        "description": (
            f"Hub federado ODKN v0.4 / OKF v0.3 que articula {len(directorio)} geoservidores, "
            f"{len(sibling_bundles)} bundles hermanos y {total_datasets} datasets vectoriales de Bolivia."
        ),
        "license": "CC0-1.0",
        "x-odkn": {
            "base_uri": f"{BASE_URI_ROOT}catalogo/",
            "tlp_ceiling": "TLP:CLEAR",
            "prefixes": dict(STANDARD_PREFIXES),
            "type_map": {
                "Classification": "data",
                "Crosswalk": "data",
            },
        },
    }
    root_lines = [
        "# Catálogo Federado de Datos Geográficos de Bolivia (ODKN)",
        "",
        (
            f"Bundle raíz del catálogo federado ODKN v0.4 / OKF v0.3 para `geodatos`. "
            f"Agrupa los 4 planos de conocimiento y enlaza {len(sibling_bundles)} bundles hermanos "
            f"con {total_datasets:,} datasets vectoriales archivados."
        ),
        "",
        "## Planos del catálogo",
        "",
        f"- [Servicios OGC ({len(directorio)})](services/index.md)",
        "- [Conceptos del dominio (6)](concepts/index.md)",
        "- [Reglas de curación y operación (6)](rules/index.md)",
        "- [Clasificaciones controladas (3)](classifications/index.md)",
        "- [Datasets índice del repositorio (4)](datasets/index.md)",
        "- [Variables Contract-First (4)](variables/index.md)",
        "- [Computaciones DuckDB (2)](computations/index.md)",
        "",
        "## Bundles hermanos registrados",
        "",
    ]
    for b in sibling_bundles:
        root_lines.append(
            f"- `{b['id']}` (`{b['geoserver']}`): {b['dataset_count']} datasets — "
            f"[`{b['base_uri']}`]({b['base_uri']})"
        )
    _write_text(hub_dir / "index.md", render_markdown(root_fm, "\n".join(root_lines)))

    # 5. log.md raíz del hub
    log_body = "\n".join(
        [
            "# Registro de cambios — Catálogo Federado ODKN",
            "",
            f"## {max_day}",
            "",
            (
                f"- Sincronizado hub federado `catalogo` con {len(directorio)} servicios OGC, "
                f"{len(sibling_bundles)} bundles hermanos y {total_datasets:,} datasets archivados."
            ),
        ]
    )
    _write_text(hub_dir / "log.md", render_markdown(None, log_body))

    return hub_dir


# ---------------------------------------------------------------------------
# Registro bundles/bundles.json y guía bundles/README.md
# ---------------------------------------------------------------------------


def _load_existing_sibling_meta(bundles_dir: Path) -> list[dict[str, Any]]:
    reg_path = bundles_dir / "bundles.json"
    if reg_path.is_file():
        try:
            data = json.loads(reg_path.read_text(encoding="utf-8"))
            items = data.get("bundles")
            if isinstance(items, list):
                return [dict(b) for b in items if isinstance(b, dict) and b.get("id") != "catalogo"]
        except Exception:
            pass
    return []


def _write_registry_and_readme(
    bundles_dir: Path,
    sibling_meta: list[dict[str, Any]],
    hub_dir: Path,
) -> tuple[Path, Path]:
    sorted_siblings = sorted(
        [b for b in sibling_meta if b.get("id") != "catalogo"],
        key=lambda b: b["id"],
    )
    hub_meta = {
        "id": "catalogo",
        "path": "bundles/catalogo",
        "kind": "hub",
        "geoserver": "",
        "shard": 1,
        "total_shards": 1,
        "base_uri": f"{BASE_URI_ROOT}catalogo/",
        "dataset_count": 4,
        "file_count": _count_files(hub_dir),
    }

    normalized_bundles: list[dict[str, Any]] = [hub_meta]
    for b in sorted_siblings:
        normalized_bundles.append(
            {
                "id": b["id"],
                "path": b.get("path") or f"bundles/{b['id']}",
                "kind": b.get("kind") or "provider",
                "geoserver": b.get("geoserver") or "",
                "shard": int(b.get("shard") or 1),
                "total_shards": int(b.get("total_shards") or 1),
                "base_uri": b.get("base_uri") or f"{BASE_URI_ROOT}{b['id']}/",
                "dataset_count": int(b.get("dataset_count") or 0),
                "file_count": int(b.get("file_count") or _count_files(bundles_dir / b["id"])),
            }
        )

    total_datasets = sum(int(b["dataset_count"]) for b in sorted_siblings)
    registry = {
        "schema_version": "0.4",
        "odkn_spec": "0.4",
        "okf_spec": "0.3",
        "base_uri_root": BASE_URI_ROOT,
        "max_datasets_per_bundle": MAX_DATASETS_PER_BUNDLE,
        "total_bundles": len(normalized_bundles),
        "total_datasets": total_datasets,
        "bundles": normalized_bundles,
    }
    reg_path = bundles_dir / "bundles.json"
    _write_json(reg_path, registry)

    readme_lines = [
        "# Catálogo Federado ODKN v0.4 / OKF v0.3 (`bundles/`)",
        "",
        (
            "Este directorio contiene el catálogo federado de `geodatos` en formato "
            "[ODKN v0.4 / OKF v0.3](https://github.com/andres-chirinos/odkn), organizado como "
            "un hub central (`bundles/catalogo/`) y bundles hermanos por proveedor "
            f"(fragmentados en bloques de hasta {MAX_DATASETS_PER_BUNDLE} datasets para "
            "mantenerse muy por debajo del límite de 2.000 archivos y 50 MiB por bundle de `odkn`)."
        ),
        "",
        "## Resumen actual",
        "",
        f"- **Bundles totales:** {len(normalized_bundles)} (1 hub + {len(sorted_siblings)} bundles hermanos)",
        f"- **Datasets en bundles hermanos:** {total_datasets:,}",
        "- **Registro máquina:** [`bundles.json`](bundles.json)",
        "",
        "## Comandos",
        "",
        "```bash",
        "# Reconstruir todo el catálogo federado (solo stdlib Python 3.12)",
        "python3 -m archivar.catalogo_odkn build",
        "",
        "# Reconstruir una fuente puntual + refrescar el hub",
        "python3 -m archivar.catalogo_odkn build --fuente lapaz_sit",
        "",
        "# Validar todos los bundles con `odkn validate --strict --json`",
        "python3 -m archivar.catalogo_odkn validate",
        "",
        "# Empaquetar bundles como .tar.gz portables + SHA256SUMS",
        "python3 -m archivar.catalogo_odkn pack --out dist/odkn",
        "```",
        "",
        "## Bundles",
        "",
        "| Bundle | Tipo | Geoservidor | Parte | Datasets | Archivos |",
        "| --- | --- | --- | --- | ---: | ---: |",
    ]
    for b in normalized_bundles:
        gs_col = f"`{b['geoserver']}`" if b["geoserver"] else "—"
        part_col = f"{b['shard']}/{b['total_shards']}"
        readme_lines.append(
            f"| [`{b['id']}`]({b['id']}/index.md) | {b['kind']} | {gs_col} | {part_col} | {b['dataset_count']} | {b['file_count']} |"
        )

    readme_path = bundles_dir / "README.md"
    _write_text(readme_path, "\n".join(readme_lines) + "\n")
    return reg_path, readme_path


# ---------------------------------------------------------------------------
# API pública de construcción y actualización incremental
# ---------------------------------------------------------------------------


def construir_todo(
    repo_root: Path = REPO_ROOT,
    bundles_dir: Path = BUNDLES_DIR,
    solo_catalogo: bool = False,
    fuentes: Optional[list[str]] = None,
    incluir_geobolivia_2021: bool = True,
) -> list[dict[str, Any]]:
    """Construye todo el catálogo ODKN o un subconjunto de fuentes y actualiza el registro."""
    bundles_dir.mkdir(parents=True, exist_ok=True)
    dir_map = _directorio_by_slug(repo_root)
    paquetes_index, _ = _load_paquetes_index(repo_root)

    if solo_catalogo:
        sibling_meta = _load_existing_sibling_meta(bundles_dir)
    elif fuentes:
        existing = _load_existing_sibling_meta(bundles_dir)
        target_slugs = sorted({slugify_id(f) for f in fuentes if str(f).strip()})
        # Filtrar las entradas previas de las fuentes que se reconstruyen
        kept = [
            b
            for b in existing
            if slugify_id(b.get("geoserver_slug") or b.get("geoserver") or b["id"]) not in target_slugs
            and not any(
                b["id"] == s or (bool(_SHARD_DIR_RE.match(b["id"])) and _SHARD_DIR_RE.match(b["id"]).group(1) == s)  # type: ignore[union-attr]
                for s in target_slugs
            )
        ]
        rebuilt: list[dict[str, Any]] = []
        for s in target_slugs:
            if s == "geobolivia_2021":
                rebuilt.extend(construir_geobolivia_2021(repo_root=repo_root, bundles_dir=bundles_dir))
            else:
                rebuilt.extend(
                    construir_fuente(
                        s,
                        repo_root=repo_root,
                        bundles_dir=bundles_dir,
                        directorio_map=dir_map,
                        paquetes_index=paquetes_index,
                    )
                )
        sibling_meta = kept + rebuilt
    else:
        sibling_meta = []
        pub_dir = repo_root / "archivar" / "publicados"
        pub_slugs = sorted(p.name for p in pub_dir.iterdir() if p.is_dir()) if pub_dir.is_dir() else []
        for src_slug in pub_slugs:
            sibling_meta.extend(
                construir_fuente(
                    src_slug,
                    repo_root=repo_root,
                    bundles_dir=bundles_dir,
                    directorio_map=dir_map,
                    paquetes_index=paquetes_index,
                )
            )
        if incluir_geobolivia_2021:
            sibling_meta.extend(construir_geobolivia_2021(repo_root=repo_root, bundles_dir=bundles_dir))
        else:
            _cleanup_stale_source_bundles(bundles_dir, "geobolivia_2021", set())

    hub_dir = construir_catalogo_hub(sibling_meta, repo_root=repo_root, bundles_dir=bundles_dir)
    _write_registry_and_readme(bundles_dir, sibling_meta, hub_dir)

    reg_data = json.loads((bundles_dir / "bundles.json").read_text(encoding="utf-8"))
    return list(reg_data["bundles"])


def actualizar_fuentes_odkn(
    geoservers: Iterable[str],
    repo_root: Path = REPO_ROOT,
    bundles_dir: Path = BUNDLES_DIR,
) -> list[Path]:
    """Reconstruye los bundles hermanos de múltiples fuentes y refresca ``bundles/catalogo/`` y ``bundles/bundles.json``.

    Devuelve la lista de rutas modificadas aptas para pasar a ``git add``.
    """
    slugs = sorted({slugify_id(g) for g in geoservers if str(g).strip()})
    if not slugs:
        return []

    bundles_dir.mkdir(parents=True, exist_ok=True)
    dir_map = _directorio_by_slug(repo_root)
    paquetes_index, _ = _load_paquetes_index(repo_root)
    existing = _load_existing_sibling_meta(bundles_dir)

    kept: list[dict[str, Any]] = []
    for b in existing:
        bid = str(b.get("id") or "")
        m = _SHARD_DIR_RE.match(bid)
        base = m.group(1) if m else bid
        gs_slug = slugify_id(b.get("geoserver_slug") or b.get("geoserver") or base)
        if base in slugs or gs_slug in slugs:
            continue
        kept.append(b)

    rebuilt: list[dict[str, Any]] = []
    for s in slugs:
        if s == "geobolivia_2021":
            rebuilt.extend(construir_geobolivia_2021(repo_root=repo_root, bundles_dir=bundles_dir))
        else:
            rebuilt.extend(
                construir_fuente(
                    s,
                    repo_root=repo_root,
                    bundles_dir=bundles_dir,
                    directorio_map=dir_map,
                    paquetes_index=paquetes_index,
                )
            )

    all_siblings = kept + rebuilt
    hub_dir = construir_catalogo_hub(all_siblings, repo_root=repo_root, bundles_dir=bundles_dir)
    reg_path, readme_path = _write_registry_and_readme(bundles_dir, all_siblings, hub_dir)

    modified: list[Path] = []
    for b in rebuilt:
        p = bundles_dir / b["id"]
        if p.exists():
            modified.append(p)
    modified.extend([hub_dir, reg_path, readme_path])
    return modified


def actualizar_fuente_odkn(
    geoserver: str,
    repo_root: Path = REPO_ROOT,
    bundles_dir: Path = BUNDLES_DIR,
) -> list[Path]:
    """Reconstruye los bundles hermanos de una fuente (nombre o slug) y refresca el catálogo."""
    return actualizar_fuentes_odkn([geoserver], repo_root=repo_root, bundles_dir=bundles_dir)


# ---------------------------------------------------------------------------
# Validación y empaquetado mediante CLI `odkn` y validador OKF
# ---------------------------------------------------------------------------


def _resolve_target_bundles(bundles_dir: Path, selected: Optional[list[str]] = None) -> list[Path]:
    if selected:
        return [bundles_dir / name for name in selected]
    reg_path = bundles_dir / "bundles.json"
    if reg_path.is_file():
        data = json.loads(reg_path.read_text(encoding="utf-8"))
        return [bundles_dir / b["id"] for b in data.get("bundles", []) if b.get("id")]
    return sorted(p for p in bundles_dir.iterdir() if p.is_dir() and (p / "index.md").is_file())


def _validate_single_bundle(
    bpath: Path,
    resolved_odkn: str,
    okf_validator: Optional[str],
) -> tuple[str, bool, str, str]:
    if not bpath.is_dir():
        return bpath.name, False, "no existe el directorio", ""

    cmd = [resolved_odkn, "validate", str(bpath), "--strict", "--json"]
    if bpath.name == "catalogo":
        cmd.append("--check-crosswalk")
    proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
    try:
        findings = json.loads(proc.stdout or "[]")
    except json.JSONDecodeError:
        findings = None

    ok_odkn = proc.returncode == 0 and findings == []
    odkn_err = "" if ok_odkn else f"odkn validate exit={proc.returncode}: {(proc.stdout or proc.stderr).strip()[:600]}"

    ok_okf = True
    okf_err = ""
    if okf_validator:
        okf_proc = subprocess.run(
            [sys.executable, okf_validator, "--strict", str(bpath)],
            capture_output=True,
            text=True,
            check=False,
        )
        ok_okf = okf_proc.returncode == 0
        if not ok_okf:
            okf_err = f"okf validate: {(okf_proc.stdout + okf_proc.stderr).strip()[:600]}"

    return bpath.name, (ok_odkn and ok_okf), odkn_err, okf_err


def validar_bundles(
    bundles_dir: Path = BUNDLES_DIR,
    bundle_names: Optional[list[str]] = None,
    odkn_bin: Optional[str] = None,
    okf_validator: Optional[str] = None,
    jobs: Optional[int] = None,
) -> int:
    """Valida bundles con ``odkn validate --strict --json`` y opcionalmente ``validate.py --strict``."""
    resolved_odkn = odkn_bin or shutil.which("odkn")
    if not resolved_odkn:
        print("Error: no se encontró el binario 'odkn'. Usa --odkn-bin o instala el paquete odkn.", file=sys.stderr)
        return 2

    targets = _resolve_target_bundles(bundles_dir, bundle_names)
    if not targets:
        print(f"Error: no se encontraron bundles en {bundles_dir}", file=sys.stderr)
        return 2

    max_workers = max(1, jobs if jobs is not None else min(4, os.cpu_count() or 1))
    failed = 0

    if max_workers == 1 or len(targets) == 1:
        results = [_validate_single_bundle(b, resolved_odkn, okf_validator) for b in targets]
    else:
        with concurrent.futures.ThreadPoolExecutor(max_workers=max_workers) as pool:
            results = list(pool.map(lambda b: _validate_single_bundle(b, resolved_odkn, okf_validator), targets))

    for name, ok, odkn_err, okf_err in results:
        if ok:
            print(f"[OK] {name}", flush=True)
        else:
            failed += 1
            print(f"[FAIL] {name}", file=sys.stderr, flush=True)
            if odkn_err:
                print(f"  {odkn_err}", file=sys.stderr, flush=True)
            if okf_err:
                print(f"  {okf_err}", file=sys.stderr, flush=True)

    print(f"Validación completada: {len(targets) - failed}/{len(targets)} bundles aprobados.", flush=True)
    return 0 if failed == 0 else 1


def empaquetar_bundles(
    out_dir: Path,
    bundles_dir: Path = BUNDLES_DIR,
    bundle_names: Optional[list[str]] = None,
    odkn_bin: Optional[str] = None,
) -> int:
    """Empaqueta bundles con ``odkn pack`` y genera ``SHA256SUMS`` + ``SHA256SUMS.json`` (METHODOLOGY §7)."""
    resolved_odkn = odkn_bin or shutil.which("odkn")
    if not resolved_odkn:
        print("Error: no se encontró el binario 'odkn'. Usa --odkn-bin o instala el paquete odkn.", file=sys.stderr)
        return 2

    targets = _resolve_target_bundles(bundles_dir, bundle_names)
    if not targets:
        print(f"Error: no se encontraron bundles en {bundles_dir}", file=sys.stderr)
        return 2

    out_dir.mkdir(parents=True, exist_ok=True)
    reg_by_id: dict[str, dict[str, Any]] = {}
    reg_path = bundles_dir / "bundles.json"
    if reg_path.is_file():
        for b in json.loads(reg_path.read_text(encoding="utf-8")).get("bundles", []):
            if b.get("id"):
                reg_by_id[b["id"]] = b

    manifest_entries: list[dict[str, Any]] = []
    sha_lines: list[str] = []

    for bpath in sorted(targets, key=lambda p: p.name):
        bid = bpath.name
        tar_name = f"{bid}.tar.gz"
        tar_path = out_dir / tar_name
        proc = subprocess.run(
            [resolved_odkn, "pack", str(bpath), "-o", str(tar_path)],
            capture_output=True,
            text=True,
            check=False,
        )
        if proc.returncode != 0:
            print(f"[FAIL] odkn pack {bid}: {(proc.stderr or proc.stdout).strip()}", file=sys.stderr)
            return 1
        digest = _sha256_file(tar_path)
        size_b = tar_path.stat().st_size
        base_uri = (reg_by_id.get(bid) or {}).get("base_uri") or f"{BASE_URI_ROOT}{bid}/"
        manifest_entries.append(
            {
                "tarball": tar_name,
                "bundle_id": bid,
                "sha256": digest,
                "bytes": size_b,
                "base_uri": base_uri,
                "snapshot_generation": 1,
            }
        )
        sha_lines.append(f"{digest}  {tar_name}")

    _write_text(out_dir / "SHA256SUMS", "\n".join(sha_lines) + "\n")
    _write_json(
        out_dir / "SHA256SUMS.json",
        {
            "schema_version": "0.4",
            "base_uri_root": BASE_URI_ROOT,
            "bundles": manifest_entries,
        },
    )
    print(f"Empaquetados {len(manifest_entries)} bundles en {out_dir}")
    return 0


# ---------------------------------------------------------------------------
# Interfaz de línea de comandos
# ---------------------------------------------------------------------------


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="python3 -m archivar.catalogo_odkn",
        description="Genera, valida y empaqueta el catálogo federado ODKN v0.4 / OKF v0.3 de geodatos.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_build = sub.add_parser("build", help="Construir bundles ODKN bajo bundles/")
    p_build.add_argument("--fuente", action="append", dest="fuentes", help="Slug o nombre de geoservidor (repetible)")
    p_build.add_argument("--solo-catalogo", action="store_true", help="Reconstruir únicamente bundles/catalogo/ y el registro")
    p_build.add_argument(
        "--incluir-geobolivia-2021",
        dest="incluir_geobolivia_2021",
        action="store_true",
        default=True,
        help="Incluir colección histórica geobolivia_2021 (por defecto)",
    )
    p_build.add_argument(
        "--sin-geobolivia-2021",
        dest="incluir_geobolivia_2021",
        action="store_false",
        help="Omitir colección histórica geobolivia_2021",
    )
    p_build.add_argument("--bundles-dir", type=Path, default=BUNDLES_DIR, help="Directorio de salida de bundles")

    p_val = sub.add_parser("validate", help="Validar bundles con odkn validate --strict --json")
    p_val.add_argument("--bundles-dir", type=Path, default=BUNDLES_DIR, help="Directorio de bundles")
    p_val.add_argument("--bundle", action="append", dest="bundles", help="Nombre de bundle específico (repetible)")
    p_val.add_argument("--odkn-bin", default=None, help="Ruta explícita al binario odkn")
    p_val.add_argument("--okf-validator", default=None, help="Ruta opcional a okf-generate/scripts/validate.py")
    p_val.add_argument("--jobs", type=int, default=None, help="Número de workers paralelos para validación")

    p_pack = sub.add_parser("pack", help="Empaquetar bundles como .tar.gz + SHA256SUMS")
    p_pack.add_argument("--out", type=Path, required=True, help="Directorio de salida para los archivos .tar.gz")
    p_pack.add_argument("--bundles-dir", type=Path, default=BUNDLES_DIR, help="Directorio de bundles")
    p_pack.add_argument("--bundle", action="append", dest="bundles", help="Nombre de bundle específico (repetible)")
    p_pack.add_argument("--odkn-bin", default=None, help="Ruta explícita al binario odkn")

    return parser


def main(argv: Optional[list[str]] = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)

    if args.command == "build":
        metas = construir_todo(
            repo_root=REPO_ROOT,
            bundles_dir=args.bundles_dir,
            solo_catalogo=args.solo_catalogo,
            fuentes=args.fuentes,
            incluir_geobolivia_2021=args.incluir_geobolivia_2021,
        )
        total_ds = sum(int(m["dataset_count"]) for m in metas if m["id"] != "catalogo")
        print(f"Construidos {len(metas)} bundles ({total_ds:,} datasets en bundles hermanos) en {args.bundles_dir}")
        return 0

    if args.command == "validate":
        return validar_bundles(
            bundles_dir=args.bundles_dir,
            bundle_names=args.bundles,
            odkn_bin=args.odkn_bin,
            okf_validator=args.okf_validator,
            jobs=args.jobs,
        )

    if args.command == "pack":
        return empaquetar_bundles(
            out_dir=args.out,
            bundles_dir=args.bundles_dir,
            bundle_names=args.bundles,
            odkn_bin=args.odkn_bin,
        )

    return 2


if __name__ == "__main__":
    raise SystemExit(main())
