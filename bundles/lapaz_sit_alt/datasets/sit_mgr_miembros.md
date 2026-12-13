---
type: "Dataset"
title: "mgr_miembros"
description: "Capa vectorial sit:mgr_miembros de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit_alt"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_mgr_miembros"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_mgr_miembros)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_mgr_miembros/metadata.json"
    title: "Metadatos de sit:mgr_miembros en geodatos"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "mgr_miembros"
    alt_label:
      - "sit:mgr_miembros"
      - "geodatosbolivia_lapaz_sit_alt_sit_mgr_miembros"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_mgr_miembros/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2492573
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_mgr_miembros/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 20927713
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit_alt.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  coverage:
    spatial_bbox: [-69.0, -90.0, -69.0, -90.0]
---

# mgr_miembros

Capa vectorial sit:mgr_miembros de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:mgr_miembros`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_mgr_miembros`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_mgr_miembros)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 18209
- **Extensión WGS84:** `[-69.0, -90.0, -69.0, -90.0]`

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_mgr_miembros) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_mgr_miembros`).
[^metadata]: Metadatos de sit:mgr_miembros en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_mgr_miembros/metadata.json`).
