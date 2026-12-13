---
type: "Dataset"
title: "LP 08/12/2021"
description: "Capa geográfica publicada en el catálogo local de GeoBolivia."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lp_08122021_2b1e5ce9"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lp_08122021_2b1e5ce9)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_08122021_2b1e5ce9/metadata.json"
    title: "Metadatos de geonode:lp_08122021_2b1e5ce9 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_08122021_2b1e5ce9/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "LP 08/12/2021"
    alt_label:
      - "geonode:lp_08122021_2b1e5ce9"
      - "geodatosbolivia_planificacion_geobolivia_geonode_lp_08122021_2b1e5ce9"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lp_08122021_2b1e5ce9/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 117061
      sha256: "1f19db33dc9861ee7ea491637dd505a9f7d67aa2b00574d03f88a93129cb373c"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lp_08122021_2b1e5ce9/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 397421
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lp_08122021_2b1e5ce9/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 36285
      sha256: "8a75a79c26b1cf26f6883b5d0f8a970514204603555c108f90fc7d115ba16967"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_08122021_2b1e5ce9/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_08122021_2b1e5ce9/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_08122021_2b1e5ce9/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.232105, -19.126445, -66.914833, -18.664253]
---

# LP 08/12/2021

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:lp_08122021_2b1e5ce9`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_lp_08122021_2b1e5ce9`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lp_08122021_2b1e5ce9)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-67.232105, -19.126445, -66.914833, -18.664253]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_08122021_2b1e5ce9/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lp_08122021_2b1e5ce9) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lp_08122021_2b1e5ce9`).
[^metadata]: Metadatos de geonode:lp_08122021_2b1e5ce9 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_08122021_2b1e5ce9/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_08122021_2b1e5ce9/datapackage.json`).
