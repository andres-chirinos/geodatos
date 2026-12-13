---
type: "Dataset"
title: "AAPS_UP_PTAR activo todos"
description: "Capa vectorial c_bo_aaps:public_ptar_activo_todos de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_aaps_public_ptar_activo_todos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_aaps_public_ptar_activo_todos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_aaps_public_ptar_activo_todos/metadata.json"
    title: "Metadatos de c_bo_aaps:public_ptar_activo_todos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_aaps_public_ptar_activo_todos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "AAPS_UP_PTAR activo todos"
    alt_label:
      - "c_bo_aaps:public_ptar_activo_todos"
      - "geodatosbolivia_mmaya_oieau_c_bo_aaps_public_ptar_activo_todos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_aaps_public_ptar_activo_todos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 14161
      sha256: "ab30299d868166a4fd0fcd837abfdaa62beca8fa4773556912800969a4d6756d"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_aaps_public_ptar_activo_todos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 92631
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_aaps_public_ptar_activo_todos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24713
      sha256: "ee4e5ef8c944dc1795d8ce2653f67aeaf0e7fc672d17065a7fc67a9c7f23e3d5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_aaps_public_ptar_activo_todos/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_aaps_public_ptar_activo_todos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_aaps_public_ptar_activo_todos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.872648, -22.759318, -60.008295, -10.991316]
---

# AAPS_UP_PTAR activo todos

Capa vectorial c_bo_aaps:public_ptar_activo_todos de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_bo_aaps:public_ptar_activo_todos`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_bo_aaps_public_ptar_activo_todos`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_aaps_public_ptar_activo_todos)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:5355`
- **Número de entidades:** 60
- **Extensión WGS84:** `[-65.872648, -22.759318, -60.008295, -10.991316]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_aaps_public_ptar_activo_todos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_aaps_public_ptar_activo_todos) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_aaps_public_ptar_activo_todos`).
[^metadata]: Metadatos de c_bo_aaps:public_ptar_activo_todos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_aaps_public_ptar_activo_todos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_aaps_public_ptar_activo_todos/datapackage.json`).
