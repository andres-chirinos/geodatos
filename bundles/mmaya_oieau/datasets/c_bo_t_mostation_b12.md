---
type: "Dataset"
title: "t_mostation_B12"
description: "Capa vectorial c_bo:t_mostation_B12 de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_t_mostation_b12"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_t_mostation_b12)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_mostation_b12/metadata.json"
    title: "Metadatos de c_bo:t_mostation_B12 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_mostation_b12/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "t_mostation_B12"
    alt_label:
      - "c_bo:t_mostation_B12"
      - "geodatosbolivia_mmaya_oieau_c_bo_t_mostation_b12"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_t_mostation_b12/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 248902
      sha256: "26a5ce9dbb56c86e0cdfe27f5385938ff164aef54e505c0dec70b243e83d9f82"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_t_mostation_b12/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3703957
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_t_mostation_b12/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 104430
      sha256: "1714cd621b8fcbf55a3b8b3b08c938e0d5fa5a769eae2e70db3ce2382b15dc91"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_mostation_b12/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_mostation_b12/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_mostation_b12/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.464784, -17.669548, -65.627435, -17.260205]
---

# t_mostation_B12

Capa vectorial c_bo:t_mostation_B12 de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_bo:t_mostation_B12`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_bo_t_mostation_b12`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_t_mostation_b12)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4265
- **Extensión WGS84:** `[-66.464784, -17.669548, -65.627435, -17.260205]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_mostation_b12/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_t_mostation_b12) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_t_mostation_b12`).
[^metadata]: Metadatos de c_bo:t_mostation_B12 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_mostation_b12/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_mostation_b12/datapackage.json`).
