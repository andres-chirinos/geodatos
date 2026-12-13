---
type: "Dataset"
title: "Clasificación de suelos en el departamento de Chuquisaca (2000)"
description: "Información geoespacial de la clasificación del uso del suelo del departamento de Chuquisaca está representado por patrones predominantes del uso de la tierra en relación a los recursos renovables y no renovables y los sistemas de producción desarrollados e identificados en la zona estudiada"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_clas_suelos_9684eeec"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_clas_suelos_9684eeec)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_clas_suelos_9684eeec/metadata.json"
    title: "Metadatos de geonode:clas_suelos_9684eeec en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_clas_suelos_9684eeec/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Clasificación de suelos en el departamento de Chuquisaca (2000)"
    alt_label:
      - "geonode:clas_suelos_9684eeec"
      - "geodatosbolivia_planificacion_geobolivia_geonode_clas_suelos_9684eeec"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_clas_suelos_9684eeec/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 374914
      sha256: "a9cfe2e634d96f67a79aad656e00dee3f62c8af6d25786c0c7271b2dc2ff0213"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_clas_suelos_9684eeec/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1232304
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_clas_suelos_9684eeec/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 257901
      sha256: "95d0af6d8e72f70a30deaa464e1d23b2c5a4d6a2f2837ef381a3da4800b70605"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_clas_suelos_9684eeec/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_clas_suelos_9684eeec/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_clas_suelos_9684eeec/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.693227, -21.511627, -62.196032, -18.343916]
---

# Clasificación de suelos en el departamento de Chuquisaca (2000)

Información geoespacial de la clasificación del uso del suelo del departamento de Chuquisaca está representado por patrones predominantes del uso de la tierra en relación a los recursos renovables y no renovables y los sistemas de producción desarrollados e identificados en la zona estudiada

## Ficha técnica

- **Capa original:** `geonode:clas_suelos_9684eeec`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_clas_suelos_9684eeec`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_clas_suelos_9684eeec)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 202
- **Extensión WGS84:** `[-65.693227, -21.511627, -62.196032, -18.343916]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_clas_suelos_9684eeec/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_clas_suelos_9684eeec) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_clas_suelos_9684eeec`).
[^metadata]: Metadatos de geonode:clas_suelos_9684eeec en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_clas_suelos_9684eeec/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_clas_suelos_9684eeec/datapackage.json`).
