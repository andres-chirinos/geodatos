---
type: "Dataset"
title: "Tangarameyerdeschauenseei"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_tangarameyerdeschauenseei_feb61511"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_tangarameyerdeschauenseei_feb61511)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tangarameyerdeschauenseei_feb61511/metadata.json"
    title: "Metadatos de geonode:tangarameyerdeschauenseei_feb61511 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tangarameyerdeschauenseei_feb61511/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Tangarameyerdeschauenseei"
    alt_label:
      - "geonode:tangarameyerdeschauenseei_feb61511"
      - "geodatosbolivia_planificacion_geobolivia_geonode_tangarameyerdeschauenseei_feb61511"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_tangarameyerdeschauenseei_feb61511/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9912
      sha256: "14dbf4c4e7df2c699069f871b551989e8a66d906783985ef2e14aabe1289150b"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_tangarameyerdeschauenseei_feb61511/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 250738
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_tangarameyerdeschauenseei_feb61511/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 39982
      sha256: "53defd34e0382d341bb218281b69ba18bc3e70447e3b4ce4b4e1c1fc28a0a66e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tangarameyerdeschauenseei_feb61511/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tangarameyerdeschauenseei_feb61511/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tangarameyerdeschauenseei_feb61511/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.499994, -14.699998, -68.708328, -14.024998]
---

# Tangarameyerdeschauenseei

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:tangarameyerdeschauenseei_feb61511`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_tangarameyerdeschauenseei_feb61511`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_tangarameyerdeschauenseei_feb61511)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 124
- **Extensión WGS84:** `[-69.499994, -14.699998, -68.708328, -14.024998]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tangarameyerdeschauenseei_feb61511/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_tangarameyerdeschauenseei_feb61511) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_tangarameyerdeschauenseei_feb61511`).
[^metadata]: Metadatos de geonode:tangarameyerdeschauenseei_feb61511 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tangarameyerdeschauenseei_feb61511/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tangarameyerdeschauenseei_feb61511/datapackage.json`).
