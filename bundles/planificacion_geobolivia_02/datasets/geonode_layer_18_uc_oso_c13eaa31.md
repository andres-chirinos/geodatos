---
type: "Dataset"
title: "Layer 18 uc oso"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_layer_18_uc_oso_c13eaa31"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_layer_18_uc_oso_c13eaa31)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_18_uc_oso_c13eaa31/metadata.json"
    title: "Metadatos de geonode:layer_18_uc_oso_c13eaa31 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_18_uc_oso_c13eaa31/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Layer 18 uc oso"
    alt_label:
      - "geonode:layer_18_uc_oso_c13eaa31"
      - "geodatosbolivia_planificacion_geobolivia_geonode_layer_18_uc_oso_c13eaa31"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_layer_18_uc_oso_c13eaa31/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 292680
      sha256: "1086eea7e5d5b49d7cf065a87d0344df15032d9e0e1a9ba3b9bdeebf4c7407ef"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_layer_18_uc_oso_c13eaa31/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 559000
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_layer_18_uc_oso_c13eaa31/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 58367
      sha256: "e6d95ab5040fac7dfad33f55b6a5e4bc471b1892758592fbd4550606b397d4af"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_18_uc_oso_c13eaa31/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_18_uc_oso_c13eaa31/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_18_uc_oso_c13eaa31/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.22755, -22.727362, -63.103941, -13.557438]
---

# Layer 18 uc oso

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:layer_18_uc_oso_c13eaa31`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_layer_18_uc_oso_c13eaa31`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_layer_18_uc_oso_c13eaa31)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-69.22755, -22.727362, -63.103941, -13.557438]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_18_uc_oso_c13eaa31/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_layer_18_uc_oso_c13eaa31) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_layer_18_uc_oso_c13eaa31`).
[^metadata]: Metadatos de geonode:layer_18_uc_oso_c13eaa31 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_18_uc_oso_c13eaa31/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_18_uc_oso_c13eaa31/datapackage.json`).
