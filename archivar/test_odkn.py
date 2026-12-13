"""Pruebas unitarias e integración para el catálogo federado ODKN (`archivar/catalogo_odkn.py`)."""

from __future__ import annotations

import csv
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any, Optional

import pytest

try:
    import yaml  # type: ignore[import-untyped]
except ImportError:  # pragma: no cover - entorno mínimo solo stdlib
    yaml = None

from archivar import catalogo_odkn as mod

SLUG_RE = re.compile(r"^[a-z0-9][a-z0-9_-]*$")
FOOTNOTE_DEF_RE = re.compile(r"^\[\^([^\]\s]+)\]:", re.MULTILINE)
FOOTNOTE_REF_RE = re.compile(r"\[\^([^\]\s]+)\](?!:)")


# ---------------------------------------------------------------------------
# Utilidades de apoyo para las pruebas
# ---------------------------------------------------------------------------


def _find_odkn_bin() -> Optional[str]:
    """Localiza el binario `odkn` en ODKN_BIN, PATH o junto al intérprete Python activo."""
    env_bin = os.environ.get("ODKN_BIN")
    if env_bin and Path(env_bin).is_file():
        return env_bin
    found = shutil.which("odkn")
    if found:
        return found
    sibling = Path(sys.executable).parent / "odkn"
    if sibling.is_file() and os.access(sibling, os.X_OK):
        return str(sibling)
    return None


def _parse_yaml_scalar_fallback(token: str) -> Any:
    t = token.strip()
    if t == "null":
        return None
    if t == "true":
        return True
    if t == "false":
        return False
    if t == "{}":
        return {}
    if t == "[]":
        return []
    if t.startswith('"') or (t.startswith("[") and t.endswith("]")):
        return json.loads(t)
    try:
        return int(t)
    except ValueError:
        pass
    try:
        return float(t)
    except ValueError:
        return t


def _parse_yaml_fallback(yaml_text: str) -> dict[str, Any]:
    """Parser ligero de respaldo para el subconjunto YAML 1.2 emitido por `dump_frontmatter`."""
    lines = [ln for ln in yaml_text.splitlines() if ln.strip()]

    def _parse_key(raw_key: str) -> str:
        rk = raw_key.strip()
        if rk.startswith('"'):
            return str(json.loads(rk))
        return rk

    def _split_kv(text: str) -> tuple[str, str]:
        if text.startswith('"'):
            dec = json.JSONDecoder()
            key, end = dec.raw_decode(text)
            rest = text[end:].lstrip()
            assert rest.startswith(":"), f"Clave YAML inválida: {text}"
            return str(key), rest[1:].strip()
        key, sep, val = text.partition(":")
        assert sep == ":", f"Línea YAML inválida: {text}"
        return _parse_key(key), val.strip()

    def _parse_block(idx: int, indent: int) -> tuple[Any, int]:
        if idx >= len(lines):
            return {}, idx
        line = lines[idx]
        cur_indent = len(line) - len(line.lstrip(" "))
        stripped = line[cur_indent:]

        if stripped.startswith("- ") or stripped == "-":
            arr: list[Any] = []
            while idx < len(lines):
                ln = lines[idx]
                ind = len(ln) - len(ln.lstrip(" "))
                if ind != indent:
                    break
                s = ln[ind:]
                if not (s.startswith("- ") or s == "-"):
                    break
                rest = s[2:].strip() if s.startswith("- ") else ""
                if not rest:
                    child, idx = _parse_block(idx + 1, indent + 2)
                    arr.append(child)
                elif rest == "{}":
                    arr.append({})
                    idx += 1
                elif ":" in rest and not rest.startswith('"') or (rest.startswith('"') and '":' in rest):
                    # Elemento dict en lista
                    k, v_str = _split_kv(rest)
                    item: dict[str, Any] = {}
                    idx += 1
                    if v_str == "":
                        val, idx = _parse_block(idx, indent + 4)
                    else:
                        val = _parse_yaml_scalar_fallback(v_str)
                    item[k] = val
                    while idx < len(lines):
                        ln2 = lines[idx]
                        ind2 = len(ln2) - len(ln2.lstrip(" "))
                        if ind2 < indent + 2:
                            break
                        if ind2 == indent + 2 and not ln2[ind2:].startswith("- "):
                            k2, v2_str = _split_kv(ln2[ind2:])
                            idx += 1
                            if v2_str == "":
                                val2, idx = _parse_block(idx, indent + 4)
                            else:
                                val2 = _parse_yaml_scalar_fallback(v2_str)
                            item[k2] = val2
                        else:
                            break
                    arr.append(item)
                else:
                    arr.append(_parse_yaml_scalar_fallback(rest))
                    idx += 1
            return arr, idx

        mapping: dict[str, Any] = {}
        while idx < len(lines):
            ln = lines[idx]
            ind = len(ln) - len(ln.lstrip(" "))
            if ind != indent:
                break
            s = ln[ind:]
            if s.startswith("- "):
                break
            k, v_str = _split_kv(s)
            idx += 1
            if v_str == "":
                val, idx = _parse_block(idx, indent + 2)
            else:
                val = _parse_yaml_scalar_fallback(v_str)
            mapping[k] = val
        return mapping, idx

    parsed, _ = _parse_block(0, 0)
    assert isinstance(parsed, dict)
    return parsed


def _parse_frontmatter(md_text: str) -> tuple[Optional[dict[str, Any]], str]:
    """Separa y parsea el frontmatter YAML (si existe) y el cuerpo Markdown."""
    if not md_text.startswith("---\n"):
        return None, md_text
    end_idx = md_text.find("\n---\n", 4)
    assert end_idx != -1, "Frontmatter YAML sin cierre '---'"
    raw_yaml = md_text[4:end_idx]
    body = md_text[end_idx + 5 :]
    if yaml is not None:
        data = yaml.safe_load(raw_yaml)
        assert isinstance(data, dict)
        return data, body
    return _parse_yaml_fallback(raw_yaml), body


def _read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def _write_json(path: Path, obj: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def _write_csv(path: Path, fieldnames: list[str], rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({k: row.get(k, "") for k in fieldnames})


def _snapshot_tree(root: Path) -> dict[str, str]:
    """Devuelve {ruta_relativa: sha256_hex} de todos los archivos bajo `root`."""
    snap: dict[str, str] = {}
    for p in sorted(root.rglob("*")):
        if p.is_file():
            rel = p.relative_to(root).as_posix()
            snap[rel] = hashlib.sha256(p.read_bytes()).hexdigest()
    return snap


def _build_synthetic_repo(tmp_path: Path) -> tuple[Path, Path]:
    """Crea un repositorio `geodatos` sintético completo y devuelve `(repo_root, bundles_dir)`."""
    repo = tmp_path / "repo"
    bundles = tmp_path / "bundles"

    # 1. descubrir/directorio.json (incluye HTTPS activo, HTTP-only y uno sin publicar)
    directorio = [
        {
            "nombre": "lapaz.sit",
            "descripcion": "Gobierno Autónomo Municipal de La Paz (SIT)",
            "ows": "https://sitservicios.lapaz.bo/geoserver/ows",
            "wms": True,
            "wfs": True,
        },
        {
            "nombre": "udape.sig",
            "descripcion": "UDAPE — Sistema de Información Geográfica",
            "ows": "http://sig.udape.gob.bo/geoserver/ows",
            "wms": True,
            "wfs": True,
        },
        {
            "nombre": "senamhi.geo",
            "descripcion": "SENAMHI Bolivia (sin publicar aún)",
            "ows": "https://geo.senamhi.gob.bo/geoserver/ows",
            "wms": True,
            "wfs": False,
        },
    ]
    _write_json(repo / "descubrir" / "directorio.json", directorio)

    # 2. CSVs de índices del repositorio
    _write_csv(
        repo / "descubrir" / "capas.csv",
        [
            "geoserver", "nombre", "titulo", "descripcion", "epsg",
            "min_x", "max_x", "min_y", "max_y", "wms", "wfs",
            "fecha_encontrado", "fecha_removido",
        ],
        [
            {
                "geoserver": "lapaz.sit",
                "nombre": "sit:distritos_lapaz",
                "titulo": "Distritos Municipales de La Paz",
                "descripcion": "Límites distritales",
                "epsg": "4326",
                "min_x": "-68.25",
                "max_x": "-68.02",
                "min_y": "-16.62",
                "max_y": "-16.40",
                "wms": "True",
                "wfs": "True",
                "fecha_encontrado": "2026-01-10",
                "fecha_removido": "",
            },
        ],
    )
    _write_csv(
        repo / "evaluar" / "datasets.csv",
        [
            "geoserver", "nombre", "descripcion", "wfs_activo", "fallas_wfs_90d",
            "bbox_area", "n_features", "bytes_estimados", "geometria_valida",
            "errores_evaluar", "errores_archivar", "archivado",
            "fecha_ultima_evaluacion", "fecha_ultimo_archivo_intento", "fecha_archivado",
        ],
        [
            {
                "geoserver": "lapaz.sit",
                "nombre": "sit:distritos_lapaz",
                "descripcion": "Límites distritales",
                "wfs_activo": "True",
                "fallas_wfs_90d": "0",
                "bbox_area": "0.05",
                "n_features": "23",
                "bytes_estimados": "40960",
                "geometria_valida": "True",
                "errores_evaluar": "0",
                "errores_archivar": "0",
                "archivado": "True",
                "fecha_ultima_evaluacion": "2026-05-01",
                "fecha_ultimo_archivo_intento": "2026-05-01",
                "fecha_archivado": "2026-05-01",
            },
        ],
    )

    # 3. archivar/blacklist.json
    _write_json(repo / "archivar" / "blacklist.json", {"geoservers": ["ejemplo.bloqueado"]})

    # 4. archivar/paquetes.csv
    gp_sha = "a" * 64
    pm_sha = "b" * 64
    _write_csv(
        repo / "archivar" / "paquetes.csv",
        [
            "geoserver", "nombre", "titulo", "descripcion", "fecha_archivado",
            "archive_item", "epsg", "bbox_area", "n_features",
            "bytes_geojson", "bytes_geoparquet", "tiene_legend_png",
            "tiene_map_png", "tiene_sample_json", "normalizado", "hash", "bytes_pmtiles",
        ],
        [
            {
                "geoserver": "lapaz.sit",
                "nombre": "sit:distritos_lapaz",
                "titulo": "Distritos Municipales de La Paz",
                "descripcion": "División político-administrativa de La Paz.",
                "fecha_archivado": "2026-05-15",
                "archive_item": "geodatosbolivia_lapaz_sit_distritos_lapaz",
                "epsg": "4326",
                "bbox_area": "0.05",
                "n_features": "23",
                "bytes_geojson": "81920",
                "bytes_geoparquet": "32768",
                "tiene_legend_png": "True",
                "tiene_map_png": "True",
                "tiene_sample_json": "True",
                "normalizado": "True",
                "hash": gp_sha[:16],
                "bytes_pmtiles": "16384",
            },
            {
                "geoserver": "lapaz.sit",
                "nombre": "sit:educación pública",
                "titulo": "Unidades Educativas",
                "descripcion": "Capa sin normalizar con acentos y espacio en nombre.",
                "fecha_archivado": "2026-05-10",
                "archive_item": "geodatosbolivia_lapaz_sit_educacion_publica",
                "epsg": "32719",
                "bbox_area": "1000000",
                "n_features": "120",
                "bytes_geojson": "54321",
                "bytes_geoparquet": "",
                "tiene_legend_png": "False",
                "tiene_map_png": "True",
                "tiene_sample_json": "False",
                "normalizado": "False",
                "hash": "",
                "bytes_pmtiles": "",
            },
            {
                "geoserver": "udape.sig",
                "nombre": "udape:pobreza_municipal",
                "titulo": "Indicador de Pobreza Municipal",
                "descripcion": "Cobertura municipal en GeoServer HTTP.",
                "fecha_archivado": "2026-04-20",
                "archive_item": "geodatosbolivia_udape_sig_pobreza_municipal",
                "epsg": "4326",
                "bbox_area": "150.0",
                "n_features": "339",
                "bytes_geojson": "250000",
                "bytes_geoparquet": "98000",
                "tiene_legend_png": "False",
                "tiene_map_png": "True",
                "tiene_sample_json": "True",
                "normalizado": "True",
                "hash": "c" * 16,
                "bytes_pmtiles": "",
            },
        ],
    )

    # 5. Publicados de lapaz_sit (catalog.json + 3 datasets: normalizado, no normalizado + UTM, huérfano)
    lp_dir = repo / "archivar" / "publicados" / "lapaz_sit"
    _write_json(lp_dir / "catalog.json", {"type": "Catalog", "id": "lapaz_sit", "stac_version": "1.1.0"})

    # 5a. Dataset normalizado completo
    ds_norm = lp_dir / "distritos_lapaz"
    _write_json(
        ds_norm / "metadata.json",
        {
            "geoserver": "lapaz.sit",
            "nombre": "sit:distritos_lapaz",
            "titulo": "Distritos Municipales de La Paz",
            "descripcion": "Polígonos oficiales de distritos de La Paz.",
            "fecha_archivado": "2026-05-15",
            "archive_item": "geodatosbolivia_lapaz_sit_distritos_lapaz",
            "epsg": 4326,
            "n_features": 23,
            "bbox": {"min_x": -68.25, "min_y": -16.62, "max_x": -68.02, "max_y": -16.40},
        },
    )
    _write_json(
        ds_norm / "datapackage.json",
        {
            "$schema": "https://datapackage.org/profiles/2.0/datapackage.json",
            "name": "distritos_lapaz",
            "resources": [
                {
                    "name": "dataset",
                    "path": "dataset.geoparquet",
                    "bytes": 32768,
                    "hash": f"sha256:{gp_sha}",
                    "schema": {"fields": [{"name": "id", "type": "integer"}]},
                }
            ],
        },
    )
    _write_json(
        ds_norm / "collection.json",
        {
            "type": "Collection",
            "stac_version": "1.1.0",
            "id": "distritos_lapaz",
            "extent": {
                "spatial": {"bbox": [[-68.2512345, -16.6234567, -68.0211111, -16.4011111]]},
                "temporal": {"interval": [["2026-05-15T00:00:00Z", None]]},
            },
            "assets": {
                "data": {"href": "dataset.geoparquet", "file:size": 32768, "file:checksum": f"1220{gp_sha}"},
                "pmtiles": {"href": "dataset.pmtiles", "file:size": 16384, "file:checksum": f"1220{pm_sha}"},
            },
        },
    )

    # 5b. Dataset sin normalizar + nombre no-ASCII + bbox UTM inválido
    ds_unnorm = lp_dir / "educacion_publica"
    _write_json(
        ds_unnorm / "metadata.json",
        {
            "geoserver": "lapaz.sit",
            "nombre": "sit:educación pública",
            "titulo": "Unidades Educativas",
            "descripcion": "Coordenadas en UTM zona 19S y nombre con acentos.",
            "fecha_archivado": "2026-05-10",
            "archive_item": "geodatosbolivia_lapaz_sit_educacion_publica",
            "epsg": 32719,
            "n_features": 120,
            "bbox": {"min_x": 585000.0, "min_y": 8165000.0, "max_x": 605000.0, "max_y": 8185000.0},
        },
    )

    # 5c. Dataset huérfano (ausente en paquetes.csv y sin datapackage/collection)
    ds_orphan = lp_dir / "capa_huerfana"
    _write_json(
        ds_orphan / "metadata.json",
        {
            "geoserver": "lapaz.sit",
            "nombre": "sit:capa_huerfana",
            "titulo": "Capa Huérfana",
            "descripcion": "Presente en publicados pero ausente en paquetes.csv.",
            "fecha_archivado": "2026-05-05",
            "archive_item": "geodatosbolivia_lapaz_sit_capa_huerfana",
            "epsg": 4326,
            "bbox": [-68.2, -16.6, -68.0, -16.4],
        },
    )

    # 6. Publicados de udape_sig (GeoServer HTTP-only)
    ud_dir = repo / "archivar" / "publicados" / "udape_sig" / "pobreza_municipal"
    _write_json(
        ud_dir / "metadata.json",
        {
            "geoserver": "udape.sig",
            "nombre": "udape:pobreza_municipal",
            "titulo": "Indicador de Pobreza Municipal",
            "descripcion": "Cobertura municipal en servidor HTTP.",
            "fecha_archivado": "2026-04-20",
            "archive_item": "geodatosbolivia_udape_sig_pobreza_municipal",
            "epsg": 4326,
            "n_features": 339,
            "bbox": [-69.6, -22.9, -57.5, -9.7],
        },
    )
    _write_json(
        ud_dir / "datapackage.json",
        {
            "$schema": "https://datapackage.org/profiles/2.0/datapackage.json",
            "name": "pobreza_municipal",
            "resources": [{"name": "dataset", "path": "dataset.geoparquet", "bytes": 98000}],
        },
    )

    # 7. Colección histórica geobolivia_2021 con colisión de slugs
    _write_csv(
        repo / "archivar" / "geobolivia_2021" / "catalogo.csv",
        [
            "coleccion", "geoserver", "fuente", "nombre", "titulo", "descripcion",
            "fecha_archivado", "archive_item", "size_bytes",
            "geojson_url", "geoparquet_url", "tiene_map_png", "tiene_sample_json",
        ],
        [
            {
                "coleccion": "geobolivia_2021",
                "geoserver": "geobolivia.2021",
                "fuente": "GeoBolivia 2021",
                "nombre": "Área: Ríos",
                "titulo": "Red Hidrográfica (versión A)",
                "descripcion": "Primera capa con nombre colisionable.",
                "fecha_archivado": "2021-04-28",
                "archive_item": "geobolivia_2021_rios_a",
                "size_bytes": "123456",
                "geojson_url": "https://archive.org/download/geobolivia_2021_rios_a/rios_a.geojson",
                "geoparquet_url": "",
                "tiene_map_png": "True",
                "tiene_sample_json": "False",
            },
            {
                "coleccion": "geobolivia_2021",
                "geoserver": "geobolivia.2021",
                "fuente": "GeoBolivia 2021",
                "nombre": "Area Rios",
                "titulo": "Red Hidrográfica (versión B)",
                "descripcion": "Segunda capa con el mismo slug base.",
                "fecha_archivado": "2021-04-28",
                "archive_item": "geobolivia_2021_rios_b",
                "size_bytes": "654321",
                "geojson_url": "https://archive.org/download/geobolivia_2021_rios_b/rios_b.geojson",
                "geoparquet_url": "https://archive.org/download/geobolivia_2021_rios_b/rios_b.geoparquet",
                "tiene_map_png": "False",
                "tiene_sample_json": "True",
            },
            {
                "coleccion": "geobolivia_2021",
                "geoserver": "geobolivia.2021",
                "fuente": "GeoBolivia 2021",
                "nombre": "area_rios",
                "titulo": "Red Hidrográfica (versión C)",
                "descripcion": "Tercera capa con el mismo slug base y sin URL explícita.",
                "fecha_archivado": "2021-04-28",
                "archive_item": "geobolivia_2021_rios_c",
                "size_bytes": "",
                "geojson_url": "",
                "geoparquet_url": "",
                "tiene_map_png": "False",
                "tiene_sample_json": "False",
            },
        ],
    )

    return repo, bundles


# ---------------------------------------------------------------------------
# 1. Primitivas e higiene (slugs, YAML 1.2, IPI/HTML, WGS84 bbox, selector)
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("Área Protegida Ñandú — Cochabamba", "area_protegida_nandu_cochabamba"),
        ("LAPAZ.SIT", "lapaz_sit"),
        ("workspace:layer_name", "workspace_layer_name"),
        ("  capa con espacios  ", "capa_con_espacios"),
        ("---___...::hola!!", "hola"),
        ("123-abc_XYZ", "123-abc_xyz"),
        ("", "item"),
        ("   ---___:::!!!   ", "item"),
        ("éñü", "enu"),
    ],
)
def test_slugify_id_estricto(raw: str, expected: str) -> None:
    slug = mod.slugify_id(raw)
    assert slug == expected
    assert SLUG_RE.match(slug)


def test_slugify_id_none_fallback() -> None:
    slug = mod.slugify_id(None)  # type: ignore[arg-type]
    assert slug == "item"
    assert SLUG_RE.match(slug)


def test_yaml_12_serializer_escapa_escalares_y_claves_ambiguas() -> None:
    payload: dict[str, Any] = {
        "okf_version": "0.3",
        "yes": "yes",
        "no": "no",
        "on": "on",
        "off": "off",
        "true": "true",
        "false": "false",
        "null": "null",
        "timestamp": "2026-12-12T00:00:00Z",
        "date_only": "2026-12-12",
        "with_colon": "clave: valor",
        "with_quotes": 'Texto con "comillas" y \'simples\'',
        "with_newline": "línea 1\nlínea 2",
        "real_bool_t": True,
        "real_bool_f": False,
        "real_int": 42,
        "real_float": 3.5,
        "skipped_none": None,
        "bbox": [-69.65, -22.9, -57.45, -9.67],
        "empty_list": [],
        "empty_dict": {},
        "nested": {
            "x-odkn": "0.4",
            "items": [
                {"id": "yes", "title": "no: on/off", "tags": ["true", "false", "0.3"]},
                {"id": "second", "coords": [1, 2, 3]},
            ],
        },
    }

    fm_text = mod.dump_frontmatter(payload)
    assert fm_text.startswith("---\n")
    assert fm_text.endswith("\n---\n")

    # Claves ambiguas YAML 1.1 deben ir entrecomilladas en la serialización cruda
    for amb_key in ("yes", "no", "on", "off", "true", "false", "null"):
        assert f'"{amb_key}": "{amb_key}"' in fm_text
    assert 'okf_version: "0.3"' in fm_text
    assert 'timestamp: "2026-12-12T00:00:00Z"' in fm_text
    assert 'with_colon: "clave: valor"' in fm_text
    assert r'with_newline: "línea 1\nlínea 2"' in fm_text
    assert "skipped_none" not in fm_text
    assert "bbox: [-69.65, -22.9, -57.45, -9.67]" in fm_text

    # Round-trip con parser de respaldo stdlib
    raw_yaml = fm_text[4:-5]
    expected = {k: v for k, v in payload.items() if v is not None}
    assert _parse_yaml_fallback(raw_yaml) == expected

    # Round-trip con PyYAML (cuando está disponible) preservando tipos exactos
    if yaml is not None:
        loaded = yaml.safe_load(raw_yaml)
        assert loaded == expected
        for str_key in ("okf_version", "yes", "no", "on", "off", "true", "false", "null", "timestamp", "date_only"):
            assert type(loaded[str_key]) is str
        assert loaded["real_bool_t"] is True
        assert loaded["real_bool_f"] is False
        assert loaded["real_int"] == 42


def test_higiene_ipi_comentarios_html_y_prosa() -> None:
    dirty = (
        "\ufeffHola\u200b mun\u202edo\U000e0001\U000e0020"
        "<!-- inyeccion oculta\nmultilinea -->"
        " <!-- fragmento --> fin\r\nsegunda\x07 linea"
    )
    cleaned = mod.sanitize_text(dirty)
    for forbidden in ("\u200b", "\ufeff", "\u202e", "\U000e0001", "\U000e0020", "<!--", "-->", "\r", "\x07"):
        assert forbidden not in cleaned
    assert "inyeccion oculta" not in cleaned
    assert "Hola mundo" in cleaned
    assert "segunda linea" in cleaned

    inline = mod.sanitize_inline("  a   b\n\tc  ", max_len=4)
    assert inline == "a b…"

    prose = mod.sanitize_prose(
        "Ver [local](../secreto.md) y [externo](https://example.org/doc) con nota[^ajena] <!-- oculto -->"
    )
    assert "<!--" not in prose
    assert "[^ajena]" not in prose
    assert r"[\^ajena]" in prose
    assert "[externo](https://example.org/doc)" in prose
    assert "(../secreto.md)" in prose and "[local](../secreto.md)" not in prose


def test_write_csv_neutraliza_formulas_pero_preserva_numeros_negativos(tmp_path: Path) -> None:
    out = tmp_path / "test.csv"
    mod._write_csv(
        out,
        ["col"],
        [{"col": "=HYPERLINK()"}, {"col": "+1+1"}, {"col": "@SUM"}, {"col": "-cmd"}, {"col": "-68.15"}],
    )
    rows = list(csv.DictReader(out.open("r", encoding="utf-8", newline="")))
    assert [r["col"] for r in rows] == ["'=HYPERLINK()", "'+1+1", "'@SUM", "'-cmd", "-68.15"]


@pytest.mark.parametrize(
    ("bbox", "expected"),
    [
        ([-69.65123456, -22.8999999, -57.45, -9.67], [-69.651235, -22.9, -57.45, -9.67]),
        ([-68.15, -16.5, -68.15, -16.5], [-68.15, -16.5, -68.15, -16.5]),
        ((-180, -90, 180, 90), [-180.0, -90.0, 180.0, 90.0]),
    ],
)
def test_wgs84_bbox_valido(bbox: Any, expected: list[float]) -> None:
    assert mod.is_valid_wgs84_bbox(bbox) == expected


@pytest.mark.parametrize(
    "invalid_bbox",
    [
        [500000.0, 8100000.0, 600000.0, 8200000.0],  # UTM metros
        [-68.0, -16.0, -69.0, -15.0],  # west > east
        [-69.0, -15.0, -68.0, -16.0],  # south > north
        [-181.0, -16.0, -68.0, -15.0],  # fuera de rango lon
        [-69.0, -91.0, -68.0, -15.0],  # fuera de rango lat
        [-69.0, float("nan"), -68.0, -15.0],
        [-69.0, -16.0, float("inf"), -15.0],
        [-69.0, -16.0, float("-inf"), -15.0],
        [True, -16.0, -68.0, -15.0],  # bool no permitido
        [-69.0, -16.0, -68.0],  # longitud != 4
        None,
        "[-69,-16,-68,-15]",
    ],
)
def test_wgs84_bbox_invalido(invalid_bbox: Any) -> None:
    assert mod.is_valid_wgs84_bbox(invalid_bbox) is None


def test_extract_bbox_rechaza_claves_faltantes_en_dict() -> None:
    assert mod._extract_bbox_for_dataset({"bbox": {"min_x": -69.0, "min_y": -16.5}}, None) is None
    assert mod._extract_bbox_for_dataset({"bbox": {"min_x": 500000, "min_y": 8100000, "max_x": 600000, "max_y": 8200000}}, None) is None
    assert mod._extract_bbox_for_dataset(
        {"bbox": {"min_x": -69.0, "min_y": -17.0, "max_x": -68.0, "max_y": -16.0}},
        None,
    ) == [-69.0, -17.0, -68.0, -16.0]


@pytest.mark.parametrize(
    "selector",
    [
        "workspace:layer_name",
        "sit:distritos-2026.v1",
        "GetCapabilities",
        "ns1/sub:capa_01",
    ],
)
def test_resource_selector_valido(selector: str) -> None:
    assert mod.is_valid_selector(selector) is True


@pytest.mark.parametrize(
    "selector",
    [
        "",
        "ws:capa con espacio",
        "ws:educación",
        "ws:../etc/passwd",
        "a..b",
        ":sin_prefijo",
        "-guion_inicial",
        "a" * 260,
    ],
)
def test_resource_selector_invalido(selector: str) -> None:
    assert mod.is_valid_selector(selector) is False


# ---------------------------------------------------------------------------
# 2. Generación de bundles hermanos por fuente (`construir_fuente`)
# ---------------------------------------------------------------------------


def test_construir_fuente_normalizado_no_normalizado_huerfano_y_utm(tmp_path: Path) -> None:
    repo, bundles = _build_synthetic_repo(tmp_path)

    metas = mod.construir_fuente("lapaz.sit", repo_root=repo, bundles_dir=bundles)
    assert len(metas) == 1
    meta = metas[0]
    assert meta["id"] == "lapaz_sit"
    assert meta["kind"] == "provider"
    assert meta["shard"] == 1 and meta["total_shards"] == 1
    assert meta["dataset_count"] == 3

    bdir = bundles / "lapaz_sit"
    assert (bdir / ".gitattributes").read_text(encoding="utf-8") == "* text=auto eol=lf\n"

    # Root index.md y log.md
    root_fm, _ = _parse_frontmatter((bdir / "index.md").read_text(encoding="utf-8"))
    assert root_fm is not None
    assert root_fm["okf_version"] == "0.3"
    assert root_fm["x-odkn"]["tlp_ceiling"] == "TLP:CLEAR"
    assert _parse_frontmatter((bdir / "log.md").read_text(encoding="utf-8"))[0] is None
    assert _parse_frontmatter((bdir / "datasets" / "index.md").read_text(encoding="utf-8"))[0] is None
    assert _parse_frontmatter((bdir / "services" / "index.md").read_text(encoding="utf-8"))[0] is None

    # --- 2a. Dataset normalizado (`distritos_lapaz`) ---
    norm_md = (bdir / "datasets" / "distritos_lapaz.md").read_text(encoding="utf-8")
    norm_fm, norm_body = _parse_frontmatter(norm_md)
    assert norm_fm is not None
    assert "verified" not in norm_fm
    assert norm_fm["type"] == "Dataset"

    x_norm = norm_fm["x-odkn"]
    assert x_norm["class"] == "data"
    assert x_norm["coverage"]["spatial_bbox"] == [-68.251234, -16.623457, -68.021111, -16.401111]

    dist_by_fmt = {d["format"]: d for d in x_norm["distributions"]}
    assert set(dist_by_fmt) == {"geoparquet", "geojson", "pmtiles"}
    assert dist_by_fmt["geoparquet"]["byte_size"] == 32768
    assert dist_by_fmt["geoparquet"]["sha256"] == "a" * 64
    assert dist_by_fmt["geojson"]["byte_size"] == 81920
    assert dist_by_fmt["pmtiles"]["byte_size"] == 16384
    assert dist_by_fmt["pmtiles"]["sha256"] == "b" * 64

    meta_stds = {m["standard"] for m in x_norm["metadata"]}
    assert meta_stds == {"stac/1.1.0", "datapackage/2.0"}
    assert x_norm["contracts"][0]["standard"] == "tableschema/datapackage"
    assert x_norm["lineage"] == [{"relation": "prov:wasDerivedFrom", "path": "/services/lapaz_sit.md"}]
    rel_preds = {r["predicate"] for r in x_norm["relations"]}
    assert {"dct:spatial", "dcat:theme"} <= rel_preds

    source_ids = {s["id"] for s in norm_fm["sources"]}
    assert source_ids == {"archive", "metadata", "datapackage"}
    assert set(FOOTNOTE_DEF_RE.findall(norm_body)) == source_ids
    assert source_ids <= set(FOOTNOTE_REF_RE.findall(norm_body))

    # Layer 2: tabular-descriptor + data-service para WFS HTTPS activo
    norm_acc = _read_json(bdir / ".odkn" / "access" / "datasets" / "distritos_lapaz.access.json")
    assert norm_acc["schema_version"] == "0.4"
    assert norm_acc["concept_id"] == "datasets/distritos_lapaz"
    acc_by_kind = {r["access_kind"]: r for r in norm_acc["resources"]}
    assert set(acc_by_kind) == {"tabular-descriptor", "data-service"}
    assert acc_by_kind["tabular-descriptor"]["id"] == "geoparquet"
    assert acc_by_kind["tabular-descriptor"]["connector_id"] == "duckdb-spatial"
    assert acc_by_kind["tabular-descriptor"]["contract_ref"].endswith("/datapackage.json")
    assert acc_by_kind["tabular-descriptor"]["max_bytes_hint"] == 32768
    assert acc_by_kind["data-service"]["endpoint_uri"] == "https://sitservicios.lapaz.bo/geoserver/ows"
    assert acc_by_kind["data-service"]["resource_selector"] == "sit:distritos_lapaz"
    assert acc_by_kind["data-service"]["read_only"] is True

    # Layer 3: policy
    norm_pol = _read_json(bdir / ".odkn" / "policy" / "datasets" / "distritos_lapaz.policy.json")
    assert norm_pol["schema_version"] == "0.3"
    assert norm_pol["concept_id"] == "datasets/distritos_lapaz"
    assert norm_pol["authoritative"] is False
    assert norm_pol["access_tier_hint"] == "L0"
    assert norm_pol["client_guardrails"]["allow_external_llm_context"] is True

    # --- 2b. Dataset no normalizado + nombre no-ASCII + bbox UTM (`educacion_publica`) ---
    un_fm, _ = _parse_frontmatter((bdir / "datasets" / "educacion_publica.md").read_text(encoding="utf-8"))
    assert un_fm is not None
    assert "verified" not in un_fm
    x_un = un_fm["x-odkn"]
    assert "coverage" not in x_un  # bbox UTM rechazado limpiamente
    assert "contracts" not in x_un
    assert "metadata" not in x_un
    assert [d["format"] for d in x_un["distributions"]] == ["geojson"]

    un_acc = _read_json(bdir / ".odkn" / "access" / "datasets" / "educacion_publica.access.json")
    assert len(un_acc["resources"]) == 1  # data-service omitido por nombre no-ASCII/espacio
    assert un_acc["resources"][0]["access_kind"] == "tabular-descriptor"
    assert un_acc["resources"][0]["connector_id"] == "duckdb-tabular"
    assert un_acc["resources"][0]["max_bytes_hint"] == 54321
    assert "contract_ref" not in un_acc["resources"][0]
    assert (bdir / ".odkn" / "policy" / "datasets" / "educacion_publica.policy.json").is_file()

    # --- 2c. Dataset huérfano (`capa_huerfana`, ausente en paquetes.csv) ---
    or_fm, _ = _parse_frontmatter((bdir / "datasets" / "capa_huerfana.md").read_text(encoding="utf-8"))
    assert or_fm is not None
    assert "contracts" not in or_fm["x-odkn"]
    assert or_fm["x-odkn"]["coverage"]["spatial_bbox"] == [-68.2, -16.6, -68.0, -16.4]

    or_acc = _read_json(bdir / ".odkn" / "access" / "datasets" / "capa_huerfana.access.json")
    or_tab = next(r for r in or_acc["resources"] if r["access_kind"] == "tabular-descriptor")
    assert or_tab["max_bytes_hint"] == mod.DEFAULT_MAX_BYTES_HINT
    assert "contract_ref" not in or_tab
    assert (bdir / ".odkn" / "policy" / "datasets" / "capa_huerfana.policy.json").is_file()


def test_construir_fuente_http_only_omite_data_service(tmp_path: Path) -> None:
    repo, bundles = _build_synthetic_repo(tmp_path)

    metas = mod.construir_fuente("udape.sig", repo_root=repo, bundles_dir=bundles)
    assert len(metas) == 1
    bdir = bundles / "udape_sig"

    # Servicio HTTP no emite .odkn/access/services/udape_sig.access.json
    assert not (bdir / ".odkn" / "access" / "services" / "udape_sig.access.json").exists()
    assert (bdir / ".odkn" / "policy" / "services" / "udape_sig.policy.json").is_file()

    # Dataset mantiene tabular-descriptor pero omite data-service
    acc = _read_json(bdir / ".odkn" / "access" / "datasets" / "pobreza_municipal.access.json")
    kinds = [r["access_kind"] for r in acc["resources"]]
    assert kinds == ["tabular-descriptor"]


def test_sharding_y_limpieza_al_colapsar(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    bundles = tmp_path / "bundles"
    _write_json(
        repo / "descubrir" / "directorio.json",
        [
            {
                "nombre": "sharded.src",
                "descripcion": "Fuente de prueba fragmentada",
                "ows": "https://geo.example.org/ows",
                "wms": True,
                "wfs": True,
            }
        ],
    )

    pub_src = repo / "archivar" / "publicados" / "sharded_src"
    for idx in range(1, 6):
        _write_json(
            pub_src / f"capa_{idx:02d}" / "metadata.json",
            {
                "geoserver": "sharded.src",
                "nombre": f"ws:capa_{idx:02d}",
                "titulo": f"Capa {idx:02d}",
                "fecha_archivado": "2026-05-01",
                "archive_item": f"geodatosbolivia_sharded_src_capa_{idx:02d}",
                "bbox": [-68.2, -16.6, -68.0, -16.4],
            },
        )

    # 5 datasets con max=2 -> _01 (2), _02 (2), _03 (1)
    metas_sharded = mod.construir_fuente(
        "sharded_src", repo_root=repo, bundles_dir=bundles, max_datasets_per_bundle=2
    )
    assert [m["id"] for m in metas_sharded] == ["sharded_src_01", "sharded_src_02", "sharded_src_03"]
    assert [m["dataset_count"] for m in metas_sharded] == [2, 2, 1]
    assert all(m["total_shards"] == 3 for m in metas_sharded)
    assert [m["shard"] for m in metas_sharded] == [1, 2, 3]
    assert not (bundles / "sharded_src").exists()
    for bid in ("sharded_src_01", "sharded_src_02", "sharded_src_03"):
        assert (bundles / bid / "index.md").is_file()

    # Eliminar 3 datasets (quedan 2 <= max=2) y reconstruir -> colapsa a un solo bundle y borra _01.._03
    for idx in (3, 4, 5):
        shutil.rmtree(pub_src / f"capa_{idx:02d}")

    metas_collapsed = mod.construir_fuente(
        "sharded_src", repo_root=repo, bundles_dir=bundles, max_datasets_per_bundle=2
    )
    assert [m["id"] for m in metas_collapsed] == ["sharded_src"]
    assert metas_collapsed[0]["dataset_count"] == 2
    assert metas_collapsed[0]["shard"] == 1 and metas_collapsed[0]["total_shards"] == 1
    assert (bundles / "sharded_src" / "index.md").is_file()
    for stale in ("sharded_src_01", "sharded_src_02", "sharded_src_03"):
        assert not (bundles / stale).exists()


# ---------------------------------------------------------------------------
# 3. Generación de `geobolivia_2021` con colisiones de slugs
# ---------------------------------------------------------------------------


def test_construir_geobolivia_2021_resuelve_colisiones_de_slug(tmp_path: Path) -> None:
    repo, bundles = _build_synthetic_repo(tmp_path)

    metas = mod.construir_geobolivia_2021(repo_root=repo, bundles_dir=bundles)
    assert len(metas) == 1
    assert metas[0]["id"] == "geobolivia_2021"
    assert metas[0]["kind"] == "historical"
    assert metas[0]["dataset_count"] == 3

    bdir = bundles / "geobolivia_2021"
    ds_mds = sorted(p for p in (bdir / "datasets").glob("*.md") if p.name != "index.md")
    assert len(ds_mds) == 3

    slugs = [p.stem for p in ds_mds]
    assert len(set(slugs)) == 3
    assert "area_rios" in slugs
    for slug in slugs:
        assert SLUG_RE.match(slug)
        fm, _ = _parse_frontmatter((bdir / "datasets" / f"{slug}.md").read_text(encoding="utf-8"))
        assert fm is not None and "verified" not in fm
        assert fm["x-odkn"]["distributions"]

        acc = _read_json(bdir / ".odkn" / "access" / "datasets" / f"{slug}.access.json")
        assert acc["concept_id"] == f"datasets/{slug}"
        assert [r["access_kind"] for r in acc["resources"]] == ["tabular-descriptor"]

        pol = _read_json(bdir / ".odkn" / "policy" / "datasets" / f"{slug}.policy.json")
        assert pol["concept_id"] == f"datasets/{slug}"
        assert pol["authoritative"] is False and pol["access_tier_hint"] == "L0"


# ---------------------------------------------------------------------------
# 4. Hub federado (`construir_catalogo_hub` / `construir_todo`)
# ---------------------------------------------------------------------------


def test_construir_todo_y_hub_catalogo_completo(tmp_path: Path) -> None:
    repo, bundles = _build_synthetic_repo(tmp_path)

    all_metas = mod.construir_todo(repo_root=repo, bundles_dir=bundles)
    ids = [m["id"] for m in all_metas]
    assert ids[0] == "catalogo"
    assert set(ids) == {"catalogo", "lapaz_sit", "udape_sig", "geobolivia_2021"}

    hub = bundles / "catalogo"
    assert (hub / ".gitattributes").read_text(encoding="utf-8") == "* text=auto eol=lf\n"

    # Root index.md
    root_fm, _ = _parse_frontmatter((hub / "index.md").read_text(encoding="utf-8"))
    assert root_fm is not None
    assert root_fm["okf_version"] == "0.3"
    assert root_fm["x-odkn"]["tlp_ceiling"] == "TLP:CLEAR"
    assert root_fm["x-odkn"]["type_map"] == {"Classification": "data", "Crosswalk": "data"}

    # log.md y todos los index.md de subdirectorios SIN frontmatter
    assert _parse_frontmatter((hub / "log.md").read_text(encoding="utf-8"))[0] is None
    subdirs = ("services", "concepts", "rules", "classifications", "datasets", "variables", "computations")
    for sd in subdirs:
        sub_index = hub / sd / "index.md"
        assert sub_index.is_file(), f"Falta {sd}/index.md"
        assert _parse_frontmatter(sub_index.read_text(encoding="utf-8"))[0] is None

    # Services: todos los del directorio (incluyendo senamhi_geo no publicado)
    for srv_slug in ("lapaz_sit", "udape_sig", "senamhi_geo"):
        assert (hub / "services" / f"{srv_slug}.md").is_file()
        assert (hub / ".odkn" / "policy" / "services" / f"{srv_slug}.policy.json").is_file()

    # Concepts & Rules
    assert len([p for p in (hub / "concepts").glob("*.md") if p.name != "index.md"]) == 6
    assert len([p for p in (hub / "rules").glob("*.md") if p.name != "index.md"]) == 6
    bl_rule = (hub / "rules" / "exclusion-fuentes-blacklist.md").read_text(encoding="utf-8")
    assert "`ejemplo.bloqueado`" in bl_rule

    # Classifications: CSV locales + datapackage.json + sha256 exactos
    cls_dir = hub / "classifications"
    cls_dp_path = cls_dir / "datapackage.json"
    cls_dp = _read_json(cls_dp_path)
    cls_dp_sha = hashlib.sha256(cls_dp_path.read_bytes()).hexdigest()
    res_by_name = {r["name"]: r for r in cls_dp["resources"]}
    assert set(res_by_name) == {
        "geoservidores_bolivia",
        "sistemas_referencia_bolivia",
        "motivos_omision_normalizacion",
    }
    for name, res in res_by_name.items():
        csv_path = cls_dir / res["path"]
        assert csv_path.is_file()
        actual_sha = hashlib.sha256(csv_path.read_bytes()).hexdigest()
        assert res["hash"] == f"sha256:{actual_sha}"
        assert res["bytes"] == csv_path.stat().st_size

        cls_fm, _ = _parse_frontmatter((cls_dir / f"{name}.md").read_text(encoding="utf-8"))
        assert cls_fm is not None
        assert cls_fm["type"] == "Classification"
        assert cls_fm["x-odkn"]["distributions"][0]["sha256"] == actual_sha
        assert cls_fm["x-odkn"]["metadata"][0]["sha256"] == cls_dp_sha
        assert cls_fm["x-odkn"]["contracts"][0]["sha256"] == cls_dp_sha

    # Datasets índice + datapackage.json
    ds_dp = _read_json(hub / "datasets" / "datapackage.json")
    assert len(ds_dp["resources"]) == 4
    for slug in ("capas-descubiertas", "datasets-evaluados", "paquetes-archivados", "catalogo-geobolivia-2021"):
        assert (hub / "datasets" / f"{slug}.md").is_file()
        assert (hub / ".odkn" / "access" / "datasets" / f"{slug}.access.json").is_file()

    # Variables Contract-First: punteros con fragmento y dct:conformsTo
    conforms_count = 0
    for var_slug in ("geoserver", "epsg", "archive_item", "normalizado"):
        v_fm, _ = _parse_frontmatter((hub / "variables" / f"{var_slug}.md").read_text(encoding="utf-8"))
        assert v_fm is not None
        assert v_fm["type"] == "Variable"
        assert v_fm["resource"].startswith("/datasets/datapackage.json#paquetes_archivados/")
        if any(r["predicate"] == "dct:conformsTo" for r in v_fm["x-odkn"]["relations"]):
            conforms_count += 1
    assert conforms_count == 3

    # Computations: type Attested Computation + bloque # Computation con SQL
    for comp_slug in ("cobertura-archivado-por-fuente", "resumen-omisiones-normalizacion"):
        c_fm, c_body = _parse_frontmatter((hub / "computations" / f"{comp_slug}.md").read_text(encoding="utf-8"))
        assert c_fm is not None
        assert c_fm["type"] == "Attested Computation"
        assert c_fm["x-odkn"]["class"] == "computation"
        assert "# Computation" in c_body
        assert "```sql" in c_body

    # Registro bundles.json y README.md
    reg = _read_json(bundles / "bundles.json")
    assert reg["schema_version"] == "0.4"
    assert reg["total_bundles"] == 4
    assert reg["total_datasets"] == 3 + 1 + 3  # lapaz_sit + udape_sig + geobolivia_2021
    readme_text = (bundles / "README.md").read_text(encoding="utf-8")
    for bid in ("catalogo", "lapaz_sit", "udape_sig", "geobolivia_2021"):
        assert f"`{bid}`" in readme_text

    # Higiene global: LF-only y sin clave `verified:` en ningún Markdown del hub
    for p in hub.rglob("*"):
        if p.is_file():
            raw = p.read_bytes()
            assert b"\r" not in raw, f"CR encontrado en {p}"
            if p.suffix == ".md":
                fm, _ = _parse_frontmatter(raw.decode("utf-8"))
                if fm is not None:
                    assert "verified" not in fm


# ---------------------------------------------------------------------------
# 5. Actualización incremental (`actualizar_fuente_odkn` y `actualizar_fuentes_odkn`)
# ---------------------------------------------------------------------------


def test_actualizar_fuente_odkn_acepta_nombre_o_slug_y_es_determinista(tmp_path: Path) -> None:
    repo, bundles = _build_synthetic_repo(tmp_path)
    mod.construir_todo(repo_root=repo, bundles_dir=bundles)

    # Lista vacía -> no hace nada
    assert mod.actualizar_fuentes_odkn([], repo_root=repo, bundles_dir=bundles) == []

    # Llamada con nombre de geoservidor ("lapaz.sit")
    paths_by_name = mod.actualizar_fuente_odkn("lapaz.sit", repo_root=repo, bundles_dir=bundles)
    assert all(isinstance(p, Path) and p.exists() for p in paths_by_name)
    assert bundles / "lapaz_sit" in paths_by_name
    assert bundles / "catalogo" in paths_by_name
    assert bundles / "bundles.json" in paths_by_name
    assert bundles / "README.md" in paths_by_name

    # Los demás bundles siguen intactos en bundles.json
    reg_after = _read_json(bundles / "bundles.json")
    assert {b["id"] for b in reg_after["bundles"]} == {"catalogo", "lapaz_sit", "udape_sig", "geobolivia_2021"}

    snap_1 = _snapshot_tree(bundles)

    # Repetición usando slug ("lapaz_sit") -> 100% determinista e idempotente
    paths_by_slug = mod.actualizar_fuente_odkn("lapaz_sit", repo_root=repo, bundles_dir=bundles)
    assert paths_by_slug == paths_by_name
    assert _snapshot_tree(bundles) == snap_1

    # Múltiples fuentes mezclando nombre y slug
    paths_multi = mod.actualizar_fuentes_odkn(["lapaz.sit", "udape_sig"], repo_root=repo, bundles_dir=bundles)
    assert bundles / "lapaz_sit" in paths_multi
    assert bundles / "udape_sig" in paths_multi
    assert bundles / "catalogo" in paths_multi
    assert _snapshot_tree(bundles) == snap_1


# ---------------------------------------------------------------------------
# 6. Validación y empaquetado end-to-end con CLI oficial `odkn`
# ---------------------------------------------------------------------------


def _require_odkn() -> str:
    odkn_bin = _find_odkn_bin()
    if not odkn_bin:
        pytest.skip("Binario `odkn` no instalado en PATH ni definido en ODKN_BIN")
    return odkn_bin


def _assert_odkn_validate_clean(odkn_bin: str, target: Path, *, check_crosswalk: bool = False) -> None:
    cmd = [odkn_bin, "validate", str(target), "--strict", "--json"]
    if check_crosswalk:
        cmd.append("--check-crosswalk")
    proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
    assert proc.returncode == 0, f"odkn validate falló en {target}: {proc.stdout}\n{proc.stderr}"
    assert proc.stdout.strip() == "[]"


def test_odkn_validate_bundles_sinteticos_y_sharded(tmp_path: Path) -> None:
    odkn_bin = _require_odkn()
    repo, bundles = _build_synthetic_repo(tmp_path)

    # Construir todo el catálogo sintético (catalogo, lapaz_sit, udape_sig, geobolivia_2021)
    mod.construir_todo(repo_root=repo, bundles_dir=bundles)

    # Agregar una fuente fragmentada (5 datasets, max=2 -> _01, _02, _03)
    _write_json(
        repo / "descubrir" / "directorio.json",
        _read_json(repo / "descubrir" / "directorio.json")
        + [
            {
                "nombre": "frag.geo",
                "descripcion": "Fuente Fragmentada Sintética",
                "ows": "https://frag.example.org/ows",
                "wms": True,
                "wfs": True,
            }
        ],
    )
    for idx in range(1, 6):
        _write_json(
            repo / "archivar" / "publicados" / "frag_geo" / f"capa_{idx:02d}" / "metadata.json",
            {
                "geoserver": "frag.geo",
                "nombre": f"frag:capa_{idx:02d}",
                "titulo": f"Capa Fragmentada {idx:02d}",
                "fecha_archivado": "2026-05-20",
                "archive_item": f"geodatosbolivia_frag_geo_capa_{idx:02d}",
                "bbox": [-68.2, -16.6, -68.0, -16.4],
            },
        )
    sharded_metas = mod.construir_fuente(
        "frag_geo", repo_root=repo, bundles_dir=bundles, max_datasets_per_bundle=2
    )
    assert [m["id"] for m in sharded_metas] == ["frag_geo_01", "frag_geo_02", "frag_geo_03"]

    # Validar hub catalogo, proveedor normal, proveedor HTTP, histórico geobolivia_2021 y shards
    _assert_odkn_validate_clean(odkn_bin, bundles / "catalogo", check_crosswalk=True)
    proc_si = subprocess.run(
        [odkn_bin, "schema-index", str(bundles / "catalogo"), "--check", "--json"],
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc_si.returncode == 0, f"odkn schema-index --check falló: {proc_si.stdout}\n{proc_si.stderr}"
    _assert_odkn_validate_clean(odkn_bin, bundles / "lapaz_sit")
    _assert_odkn_validate_clean(odkn_bin, bundles / "udape_sig")
    _assert_odkn_validate_clean(odkn_bin, bundles / "geobolivia_2021")
    for shard_id in ("frag_geo_01", "frag_geo_02", "frag_geo_03"):
        _assert_odkn_validate_clean(odkn_bin, bundles / shard_id)

    # También validar vía función `validar_bundles`
    assert mod.validar_bundles(bundles_dir=bundles, odkn_bin=odkn_bin, jobs=1) == 0


def test_cli_pack_genera_tarballs_y_sha256sums_validos(tmp_path: Path) -> None:
    odkn_bin = _require_odkn()
    repo, bundles = _build_synthetic_repo(tmp_path)
    mod.construir_todo(repo_root=repo, bundles_dir=bundles)

    out_dir = tmp_path / "dist_odkn"
    proc = subprocess.run(
        [
            sys.executable,
            "-m",
            "archivar.catalogo_odkn",
            "pack",
            "--out",
            str(out_dir),
            "--bundles-dir",
            str(bundles),
            "--odkn-bin",
            odkn_bin,
        ],
        cwd=str(mod.REPO_ROOT),
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 0, f"pack CLI falló: {proc.stdout}\n{proc.stderr}"

    sha_file = out_dir / "SHA256SUMS"
    sha_json = out_dir / "SHA256SUMS.json"
    assert sha_file.is_file()
    assert sha_json.is_file()

    expected_tarballs = {
        "catalogo.tar.gz",
        "lapaz_sit.tar.gz",
        "udape_sig.tar.gz",
        "geobolivia_2021.tar.gz",
    }
    seen_tarballs: set[str] = set()
    for line in sha_file.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        digest, tar_name = line.split("  ", 1)
        tar_path = out_dir / tar_name
        assert tar_path.is_file()
        assert hashlib.sha256(tar_path.read_bytes()).hexdigest() == digest
        seen_tarballs.add(tar_name)
        _assert_odkn_validate_clean(odkn_bin, tar_path)

    assert seen_tarballs == expected_tarballs

    manifest = _read_json(sha_json)
    assert manifest["schema_version"] == "0.4"
    assert {e["tarball"] for e in manifest["bundles"]} == expected_tarballs
    for entry in manifest["bundles"]:
        tp = out_dir / entry["tarball"]
        assert entry["bytes"] == tp.stat().st_size
        assert entry["sha256"] == hashlib.sha256(tp.read_bytes()).hexdigest()


def test_smoke_catalogo_real_del_repositorio() -> None:
    real_catalogo = mod.REPO_ROOT / "bundles" / "catalogo"
    if not real_catalogo.is_dir():
        pytest.skip("bundles/catalogo no está generado en el repositorio")

    odkn_bin = _require_odkn()
    _assert_odkn_validate_clean(odkn_bin, real_catalogo, check_crosswalk=True)
    proc_si = subprocess.run(
        [odkn_bin, "schema-index", str(real_catalogo), "--check", "--json"],
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc_si.returncode == 0, f"odkn schema-index --check falló en catalogo real: {proc_si.stdout}\n{proc_si.stderr}"

    reg_path = mod.REPO_ROOT / "bundles" / "bundles.json"
    assert reg_path.is_file()
    reg = _read_json(reg_path)
    assert reg["total_bundles"] == len(reg["bundles"])
    assert any(b["id"] == "catalogo" for b in reg["bundles"])
