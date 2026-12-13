---
type: "Dataset"
title: "Límites Interdepartamentales Actualizados, Bolivia (2020)"
description: "Información geoespacial de los límites interdepartamentales actualizados de una parte del territorio nacional, estos datos corresponden a: Beni con Santa Cruz, Cochabamba con Potosí, Cochabamba con Santa Cruz, Chuquisaca con Cochabamba, Chuquisaca con Potosi, Chuquisaca con Santa Cruz, La Paz con O…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_limites_interdepartamentales_va_2298c617"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_limites_interdepartamentales_va_2298c617)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limites_interdepartamentales_va_2298c617/metadata.json"
    title: "Metadatos de geonode:limites_interdepartamentales_va_2298c617 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limites_interdepartamentales_va_2298c617/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Límites Interdepartamentales Actualizados, Bolivia (2020)"
    alt_label:
      - "geonode:limites_interdepartamentales_va_2298c617"
      - "geodatosbolivia_planificacion_geobolivia_geonode_limites_interdepartamentales_va_2298c617"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_limites_interdepartamentales_va_2298c617/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 620271
      sha256: "774cc5f8c971fea2a59569b030fd6689ac03365cd742a6e74edbdc3e5a6974cb"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_limites_interdepartamentales_va_2298c617/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1243597
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_limites_interdepartamentales_va_2298c617/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 81223
      sha256: "48263f8f5b2f2f783df19a17d4ad2134afda779e0343f7c6e8edffd41f4614dc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limites_interdepartamentales_va_2298c617/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limites_interdepartamentales_va_2298c617/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limites_interdepartamentales_va_2298c617/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.461646, -21.517323, -61.515744, -13.540057]
---

# Límites Interdepartamentales Actualizados, Bolivia (2020)

Información geoespacial de los límites interdepartamentales actualizados de una parte del territorio nacional, estos datos corresponden a: Beni con Santa Cruz, Cochabamba con Potosí, Cochabamba con Santa Cruz, Chuquisaca con Cochabamba, Chuquisaca con Potosi, Chuquisaca con Santa Cruz, La Paz con Oruro, Oruro con Potosí, Tarija con Chuquisaca. Información proporcionada por el Viceministerio de Autonomías que es parte del Ministerio de la Presidencia en fecha julio 2020.

## Ficha técnica

- **Capa original:** `geonode:limites_interdepartamentales_va_2298c617`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_limites_interdepartamentales_va_2298c617`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_limites_interdepartamentales_va_2298c617)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 77
- **Extensión WGS84:** `[-67.461646, -21.517323, -61.515744, -13.540057]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limites_interdepartamentales_va_2298c617/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_limites_interdepartamentales_va_2298c617) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_limites_interdepartamentales_va_2298c617`).
[^metadata]: Metadatos de geonode:limites_interdepartamentales_va_2298c617 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limites_interdepartamentales_va_2298c617/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limites_interdepartamentales_va_2298c617/datapackage.json`).
