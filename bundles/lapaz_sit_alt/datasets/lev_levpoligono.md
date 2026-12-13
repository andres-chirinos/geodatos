---
type: "Dataset"
title: "Levantamientos Poligonales"
description: "Capa vectorial lev:levpoligono de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit_alt"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lev_levpoligono"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lev_levpoligono)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_levpoligono/metadata.json"
    title: "Metadatos de lev:levpoligono en geodatos"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Levantamientos Poligonales"
    alt_label:
      - "lev:levpoligono"
      - "geodatosbolivia_lapaz_sit_alt_lev_levpoligono"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lev_levpoligono/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6952236
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lev_levpoligono/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 24270134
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

# Levantamientos Poligonales

Capa vectorial lev:levpoligono de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `lev:levpoligono`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lev_levpoligono`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lev_levpoligono)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 28368
- **Extensión WGS84:** `[-68.250902, -16.677235, -67.921503, -16.368481]`

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lev_levpoligono) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lev_levpoligono`).
[^metadata]: Metadatos de lev:levpoligono en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_levpoligono/metadata.json`).
