---
type: "Dataset"
title: "Levantamiento Puntos Control"
description: "Capa vectorial levantamiento:levpuntocontrol de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit_alt"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_levantamiento_levpuntocontrol"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_levantamiento_levpuntocontrol)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/levantamiento_levpuntocontrol/metadata.json"
    title: "Metadatos de levantamiento:levpuntocontrol en geodatos"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Levantamiento Puntos Control"
    alt_label:
      - "levantamiento:levpuntocontrol"
      - "geodatosbolivia_lapaz_sit_alt_levantamiento_levpuntocontrol"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_levantamiento_levpuntocontrol/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 714893
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_levantamiento_levpuntocontrol/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5296839
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit_alt.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  coverage:
    spatial_bbox: [-68.170888, -16.660659, -68.020747, -16.424714]
---

# Levantamiento Puntos Control

Capa vectorial levantamiento:levpuntocontrol de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `levantamiento:levpuntocontrol`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_levantamiento_levpuntocontrol`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_levantamiento_levpuntocontrol)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 8308
- **Extensión WGS84:** `[-68.170888, -16.660659, -68.020747, -16.424714]`

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_levantamiento_levpuntocontrol) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_levantamiento_levpuntocontrol`).
[^metadata]: Metadatos de levantamiento:levpuntocontrol en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/levantamiento_levpuntocontrol/metadata.json`).
