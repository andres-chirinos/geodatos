---
type: "Dataset"
title: "Puntos de Control"
description: "Puntos de control para levantamientos georreferenciados."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit_alt"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lev_levpuntocontrol"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lev_levpuntocontrol)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_levpuntocontrol/metadata.json"
    title: "Metadatos de lev:levpuntocontrol en geodatos"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Puntos de Control"
    alt_label:
      - "lev:levpuntocontrol"
      - "geodatosbolivia_lapaz_sit_alt_lev_levpuntocontrol"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lev_levpuntocontrol/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1700062
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lev_levpuntocontrol/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11574402
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit_alt.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  coverage:
    spatial_bbox: [-68.250902, -16.677235, -67.921503, -16.368481]
---

# Puntos de Control

Puntos de control para levantamientos georreferenciados.

## Ficha técnica

- **Capa original:** `lev:levpuntocontrol`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lev_levpuntocontrol`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lev_levpuntocontrol)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 36519
- **Extensión WGS84:** `[-68.250902, -16.677235, -67.921503, -16.368481]`

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lev_levpuntocontrol) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lev_levpuntocontrol`).
[^metadata]: Metadatos de lev:levpuntocontrol en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_levpuntocontrol/metadata.json`).
