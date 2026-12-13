---
type: "Dataset"
title: "Mapa de clasificación de suelos en el departamento de Chuquisaca_ 2000"
description: "Este mapa representa la clasificación del uso del suelo del departamento de Chuquisaca está representado por patrones predominantes del uso de la tierra en relación a los recursos renovables y no renovables y los sistemas de producción desarrollados e identificados en la zona estudiada"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_clas_suelos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_clas_suelos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_clas_suelos/metadata.json"
    title: "Metadatos de geonode:clas_suelos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_clas_suelos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de clasificación de suelos en el departamento de Chuquisaca_ 2000"
    alt_label:
      - "geonode:clas_suelos"
      - "geodatosbolivia_presidencia_geobolivia_geonode_clas_suelos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_clas_suelos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 382220
      sha256: "ffead8e0a15e1dae37e22ced30ad929a8513aa588d26a69dea22159346b29b4c"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_clas_suelos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1231402
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_clas_suelos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 257901
      sha256: "95d0af6d8e72f70a30deaa464e1d23b2c5a4d6a2f2837ef381a3da4800b70605"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_clas_suelos/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_clas_suelos/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_clas_suelos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.693227, -21.511627, -62.196032, -18.343916]
---

# Mapa de clasificación de suelos en el departamento de Chuquisaca_ 2000

Este mapa representa la clasificación del uso del suelo del departamento de Chuquisaca está representado por patrones predominantes del uso de la tierra en relación a los recursos renovables y no renovables y los sistemas de producción desarrollados e identificados en la zona estudiada

## Ficha técnica

- **Capa original:** `geonode:clas_suelos`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_clas_suelos`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_clas_suelos)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 202
- **Extensión WGS84:** `[-65.693227, -21.511627, -62.196032, -18.343916]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_clas_suelos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_clas_suelos) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_clas_suelos`).
[^metadata]: Metadatos de geonode:clas_suelos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_clas_suelos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_clas_suelos/datapackage.json`).
