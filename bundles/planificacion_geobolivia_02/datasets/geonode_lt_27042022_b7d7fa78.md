---
type: "Dataset"
title: "Lt 27/04/2022"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lt_27042022_b7d7fa78"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lt_27042022_b7d7fa78)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lt_27042022_b7d7fa78/metadata.json"
    title: "Metadatos de geonode:lt_27042022_b7d7fa78 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lt_27042022_b7d7fa78/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Lt 27/04/2022"
    alt_label:
      - "geonode:lt_27042022_b7d7fa78"
      - "geodatosbolivia_planificacion_geobolivia_geonode_lt_27042022_b7d7fa78"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lt_27042022_b7d7fa78/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6862904
      sha256: "77ff85f7bf6619aa7747b319821ca20b549f5d7b27901c6bfd9a583cb3e358b3"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lt_27042022_b7d7fa78/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 17614808
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lt_27042022_b7d7fa78/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 556560
      sha256: "601bd9ef3e308e413a0484b7f08d9cefcb1c399d7a751f37bd7e8fc277931d4f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lt_27042022_b7d7fa78/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lt_27042022_b7d7fa78/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lt_27042022_b7d7fa78/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.030185, -16.596246, -68.572275, -15.233618]
---

# Lt 27/04/2022

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:lt_27042022_b7d7fa78`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_lt_27042022_b7d7fa78`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lt_27042022_b7d7fa78)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-70.030185, -16.596246, -68.572275, -15.233618]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lt_27042022_b7d7fa78/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lt_27042022_b7d7fa78) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lt_27042022_b7d7fa78`).
[^metadata]: Metadatos de geonode:lt_27042022_b7d7fa78 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lt_27042022_b7d7fa78/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lt_27042022_b7d7fa78/datapackage.json`).
