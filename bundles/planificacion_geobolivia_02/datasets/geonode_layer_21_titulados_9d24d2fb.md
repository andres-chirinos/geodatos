---
type: "Dataset"
title: "Layer 21 titulados"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_layer_21_titulados_9d24d2fb"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_layer_21_titulados_9d24d2fb)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_21_titulados_9d24d2fb/metadata.json"
    title: "Metadatos de geonode:layer_21_titulados_9d24d2fb en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_21_titulados_9d24d2fb/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Layer 21 titulados"
    alt_label:
      - "geonode:layer_21_titulados_9d24d2fb"
      - "geodatosbolivia_planificacion_geobolivia_geonode_layer_21_titulados_9d24d2fb"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_layer_21_titulados_9d24d2fb/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5681018
      sha256: "9620c00111f5fdbdd7cfd51d9dc6c9f7278bfbaebc0acb3413a0d447d98dea53"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_layer_21_titulados_9d24d2fb/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 12023213
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_layer_21_titulados_9d24d2fb/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 863344
      sha256: "ed569921b96ad3ce0bf55e82e0978f77cd7758b2d9b7b817ce29e8edec803af9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_21_titulados_9d24d2fb/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_21_titulados_9d24d2fb/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_21_titulados_9d24d2fb/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-60.12919, -20.071699, -57.456231, -16.266317]
---

# Layer 21 titulados

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:layer_21_titulados_9d24d2fb`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_layer_21_titulados_9d24d2fb`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_layer_21_titulados_9d24d2fb)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:32721`
- **Número de entidades:** 2448
- **Extensión WGS84:** `[-60.12919, -20.071699, -57.456231, -16.266317]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_21_titulados_9d24d2fb/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_layer_21_titulados_9d24d2fb) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_layer_21_titulados_9d24d2fb`).
[^metadata]: Metadatos de geonode:layer_21_titulados_9d24d2fb en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_21_titulados_9d24d2fb/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_21_titulados_9d24d2fb/datapackage.json`).
