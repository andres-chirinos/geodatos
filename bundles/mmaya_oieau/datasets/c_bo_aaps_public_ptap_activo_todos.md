---
type: "Dataset"
title: "AAPS_UP_PTAP activo todos"
description: "Capa vectorial c_bo_aaps:public_ptap_activo_todos de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mmaya_oieau"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_aaps_public_ptap_activo_todos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_aaps_public_ptap_activo_todos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_aaps_public_ptap_activo_todos/metadata.json"
    title: "Metadatos de c_bo_aaps:public_ptap_activo_todos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_aaps_public_ptap_activo_todos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "AAPS_UP_PTAP activo todos"
    alt_label:
      - "c_bo_aaps:public_ptap_activo_todos"
      - "geodatosbolivia_mmaya_oieau_c_bo_aaps_public_ptap_activo_todos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_aaps_public_ptap_activo_todos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7860
      sha256: "55793ddcaebe73a3552c5da9d711cc03455698090fad65b98a40a61e7d201124"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_aaps_public_ptap_activo_todos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 28051
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_aaps_public_ptap_activo_todos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23949
      sha256: "7778cee3455fce6c08f4a81f736d885e862f0fea3aa0f5ddd4d6460f4e7c9c36"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mmaya_oieau.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_aaps_public_ptap_activo_todos/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_aaps_public_ptap_activo_todos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_aaps_public_ptap_activo_todos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.999426, -22.72518, -60.057494, -10.845832]
---

# AAPS_UP_PTAP activo todos

Capa vectorial c_bo_aaps:public_ptap_activo_todos de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_bo_aaps:public_ptap_activo_todos`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_bo_aaps_public_ptap_activo_todos`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_aaps_public_ptap_activo_todos)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:5355`
- **Número de entidades:** 64
- **Extensión WGS84:** `[-65.999426, -22.72518, -60.057494, -10.845832]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_aaps_public_ptap_activo_todos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_aaps_public_ptap_activo_todos) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_aaps_public_ptap_activo_todos`).
[^metadata]: Metadatos de c_bo_aaps:public_ptap_activo_todos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_aaps_public_ptap_activo_todos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_aaps_public_ptap_activo_todos/datapackage.json`).
