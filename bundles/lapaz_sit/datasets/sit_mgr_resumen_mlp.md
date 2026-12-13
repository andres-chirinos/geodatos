---
type: "Dataset"
title: "mgr_resumen_mlp"
description: "Capa vectorial sit:mgr_resumen_mlp de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_sit_mgr_resumen_mlp"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_mgr_resumen_mlp)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_mgr_resumen_mlp/metadata.json"
    title: "Metadatos de sit:mgr_resumen_mlp en geodatos"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "mgr_resumen_mlp"
    alt_label:
      - "sit:mgr_resumen_mlp"
      - "geodatosbolivia_lapaz_sit_sit_mgr_resumen_mlp"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_mgr_resumen_mlp/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 22035
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_mgr_resumen_mlp/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 786
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  coverage:
    spatial_bbox: [-1.0, -1.0, 0.0, 0.0]
---

# mgr_resumen_mlp

Capa vectorial sit:mgr_resumen_mlp de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:mgr_resumen_mlp`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_sit_mgr_resumen_mlp`](https://archive.org/details/geodatosbolivia_lapaz_sit_sit_mgr_resumen_mlp)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-1.0, -1.0, 0.0, 0.0]`

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_mgr_resumen_mlp) (`https://archive.org/details/geodatosbolivia_lapaz_sit_sit_mgr_resumen_mlp`).
[^metadata]: Metadatos de sit:mgr_resumen_mlp en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_mgr_resumen_mlp/metadata.json`).
