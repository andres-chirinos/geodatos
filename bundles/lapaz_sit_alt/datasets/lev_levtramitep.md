---
type: "Dataset"
title: "Levantamiento Tramite"
description: "Capa vectorial lev:levtramitep de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit_alt"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lev_levtramitep"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lev_levtramitep)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_levtramitep/metadata.json"
    title: "Metadatos de lev:levtramitep en geodatos"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Levantamiento Tramite"
    alt_label:
      - "lev:levtramitep"
      - "geodatosbolivia_lapaz_sit_alt_lev_levtramitep"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lev_levtramitep/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4004571
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lev_levtramitep/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 33772153
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit_alt.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  coverage:
    spatial_bbox: [-68.166458, -16.562414, -68.040236, -16.461245]
---

# Levantamiento Tramite

Capa vectorial lev:levtramitep de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `lev:levtramitep`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lev_levtramitep`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lev_levtramitep)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 43767
- **Extensión WGS84:** `[-68.166458, -16.562414, -68.040236, -16.461245]`

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lev_levtramitep) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lev_levtramitep`).
[^metadata]: Metadatos de lev:levtramitep en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_levtramitep/metadata.json`).
