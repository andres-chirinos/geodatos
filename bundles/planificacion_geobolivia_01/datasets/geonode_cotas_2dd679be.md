---
type: "Dataset"
title: "Elevaciones (m.s.n.m) del Estado Plurinacional de Bolivia (2016)"
description: "Información geoespacial de la distribución de las elevaciones o cotas que se hallan en el territorio nacional, son un número que en los mapas indica la altura de un punto sobre el nivel del mar o sobre otro plano de nivel, las unidades son metros sobre el nivel del mar (m.s.n.m). Elaborado en la se…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cotas_2dd679be"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cotas_2dd679be)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cotas_2dd679be/metadata.json"
    title: "Metadatos de geonode:cotas_2dd679be en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cotas_2dd679be/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Elevaciones (m.s.n.m) del Estado Plurinacional de Bolivia (2016)"
    alt_label:
      - "geonode:cotas_2dd679be"
      - "geodatosbolivia_planificacion_geobolivia_geonode_cotas_2dd679be"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cotas_2dd679be/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 32000
      sha256: "1249ee062f18226b75c66acdf7bb3cc0f0b6750c33a9838ccdd8111311932efd"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cotas_2dd679be/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 148216
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cotas_2dd679be/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 32961
      sha256: "a958ae7404f46f44998d59a9cf09c80f5af42e71fb4ecdb55d350ade6a0c99d7"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cotas_2dd679be/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cotas_2dd679be/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cotas_2dd679be/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.510682, -22.881091, -57.708982, -9.860117]
---

# Elevaciones (m.s.n.m) del Estado Plurinacional de Bolivia (2016)

Información geoespacial de la distribución de las elevaciones o cotas que se hallan en el territorio nacional, son un número que en los mapas indica la altura de un punto sobre el nivel del mar o sobre otro plano de nivel, las unidades son metros sobre el nivel del mar (m.s.n.m). Elaborado en la sección de cartografía del Instituto Geográfico Militar – IGM Bolivia, datos actualizados hasta 2015.

## Ficha técnica

- **Capa original:** `geonode:cotas_2dd679be`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_cotas_2dd679be`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cotas_2dd679be)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 575
- **Extensión WGS84:** `[-69.510682, -22.881091, -57.708982, -9.860117]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cotas_2dd679be/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cotas_2dd679be) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cotas_2dd679be`).
[^metadata]: Metadatos de geonode:cotas_2dd679be en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cotas_2dd679be/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cotas_2dd679be/datapackage.json`).
