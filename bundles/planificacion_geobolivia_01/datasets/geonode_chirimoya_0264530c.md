---
type: "Dataset"
title: "Chirimoya"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_chirimoya_0264530c"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_chirimoya_0264530c)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_chirimoya_0264530c/metadata.json"
    title: "Metadatos de geonode:chirimoya_0264530c en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_chirimoya_0264530c/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Chirimoya"
    alt_label:
      - "geonode:chirimoya_0264530c"
      - "geodatosbolivia_planificacion_geobolivia_geonode_chirimoya_0264530c"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_chirimoya_0264530c/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 145741
      sha256: "0c7cc0098e200355b6d14259238995eac1fcce3acdb85094e09c8243fcb89a3e"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_chirimoya_0264530c/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 396917
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_chirimoya_0264530c/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 44267
      sha256: "9cec7b9306c825099043d0a84faaab1b312dd6678f2653b514e4d8ac29d5a9a9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_chirimoya_0264530c/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_chirimoya_0264530c/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_chirimoya_0264530c/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.968776, -18.544004, -64.042709, -15.196227]
---

# Chirimoya

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:chirimoya_0264530c`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_chirimoya_0264530c`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_chirimoya_0264530c)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 11
- **Extensión WGS84:** `[-68.968776, -18.544004, -64.042709, -15.196227]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_chirimoya_0264530c/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_chirimoya_0264530c) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_chirimoya_0264530c`).
[^metadata]: Metadatos de geonode:chirimoya_0264530c en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_chirimoya_0264530c/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_chirimoya_0264530c/datapackage.json`).
