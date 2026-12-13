---
type: "Dataset"
title: "Mapa de clasificación climática_ componente térmico por el tipo de invierno"
description: "Capa vectorial geonode:clas_climatica_tipo_de_invierno de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_clas_climatica_tipo_de_invierno"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_clas_climatica_tipo_de_invierno)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_clas_climatica_tipo_de_invierno/metadata.json"
    title: "Metadatos de geonode:clas_climatica_tipo_de_invierno en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_clas_climatica_tipo_de_invierno/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de clasificación climática_ componente térmico por el tipo de invierno"
    alt_label:
      - "geonode:clas_climatica_tipo_de_invierno"
      - "geodatosbolivia_presidencia_geobolivia_geonode_clas_climatica_tipo_de_invierno"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_clas_climatica_tipo_de_invierno/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 256505
      sha256: "b900f93914f73c10328ce7e618972fc6c2c2ac15fb7ed1c5ebd18e842b2fd2bf"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_clas_climatica_tipo_de_invierno/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 479668
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_clas_climatica_tipo_de_invierno/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 87287
      sha256: "b0056f14ae666bfde118e42431f97218fbb95fdbef6931d8d494b601ea5d157e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_clas_climatica_tipo_de_invierno/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_clas_climatica_tipo_de_invierno/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_clas_climatica_tipo_de_invierno/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.651298, -22.918802, -57.429018, -9.656957]
---

# Mapa de clasificación climática_ componente térmico por el tipo de invierno

Capa vectorial geonode:clas_climatica_tipo_de_invierno de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:clas_climatica_tipo_de_invierno`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_clas_climatica_tipo_de_invierno`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_clas_climatica_tipo_de_invierno)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-69.651298, -22.918802, -57.429018, -9.656957]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_clas_climatica_tipo_de_invierno/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_clas_climatica_tipo_de_invierno) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_clas_climatica_tipo_de_invierno`).
[^metadata]: Metadatos de geonode:clas_climatica_tipo_de_invierno en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_clas_climatica_tipo_de_invierno/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_clas_climatica_tipo_de_invierno/datapackage.json`).
