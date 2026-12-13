---
type: "Dataset"
title: "Excentradeniaboliviana"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_excentradeniaboliviana_bf2bdf8b"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_excentradeniaboliviana_bf2bdf8b)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_excentradeniaboliviana_bf2bdf8b/metadata.json"
    title: "Metadatos de geonode:excentradeniaboliviana_bf2bdf8b en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_excentradeniaboliviana_bf2bdf8b/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Excentradeniaboliviana"
    alt_label:
      - "geonode:excentradeniaboliviana_bf2bdf8b"
      - "geodatosbolivia_planificacion_geobolivia_geonode_excentradeniaboliviana_bf2bdf8b"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_excentradeniaboliviana_bf2bdf8b/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3036
      sha256: "b3f08b7d7ab106ff692c5cdbaa25a9d58b3a83ec6662ef555781c1b9a5321f49"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_excentradeniaboliviana_bf2bdf8b/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3900
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_excentradeniaboliviana_bf2bdf8b/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18773
      sha256: "354de4fb6db0e8824e8523f7e743e78fb36142a19b00fa920ef77abe653d760e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_excentradeniaboliviana_bf2bdf8b/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_excentradeniaboliviana_bf2bdf8b/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_excentradeniaboliviana_bf2bdf8b/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.683327, -10.566664, -65.591661, -10.474997]
---

# Excentradeniaboliviana

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:excentradeniaboliviana_bf2bdf8b`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_excentradeniaboliviana_bf2bdf8b`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_excentradeniaboliviana_bf2bdf8b)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-65.683327, -10.566664, -65.591661, -10.474997]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_excentradeniaboliviana_bf2bdf8b/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_excentradeniaboliviana_bf2bdf8b) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_excentradeniaboliviana_bf2bdf8b`).
[^metadata]: Metadatos de geonode:excentradeniaboliviana_bf2bdf8b en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_excentradeniaboliviana_bf2bdf8b/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_excentradeniaboliviana_bf2bdf8b/datapackage.json`).
