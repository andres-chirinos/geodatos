---
type: "Dataset"
title: "mgr_survey"
description: "Capa vectorial sit:mgr_survey de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit_alt"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_mgr_survey"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_mgr_survey)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_mgr_survey/metadata.json"
    title: "Metadatos de sit:mgr_survey en geodatos"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "mgr_survey"
    alt_label:
      - "sit:mgr_survey"
      - "geodatosbolivia_lapaz_sit_alt_sit_mgr_survey"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_mgr_survey/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7241630
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_mgr_survey/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 71993835
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit_alt.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  coverage:
    spatial_bbox: [-85.763417, -80.013431, -52.236583, 0.0]
---

# mgr_survey

Capa vectorial sit:mgr_survey de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:mgr_survey`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_mgr_survey`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_mgr_survey)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 75640
- **Extensión WGS84:** `[-85.763417, -80.013431, -52.236583, 0.0]`

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_mgr_survey) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_mgr_survey`).
[^metadata]: Metadatos de sit:mgr_survey en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_mgr_survey/metadata.json`).
