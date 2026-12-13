---
type: "Dataset"
title: "Maiz grano"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_maiz_grano_7b9975c6"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_maiz_grano_7b9975c6)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_maiz_grano_7b9975c6/metadata.json"
    title: "Metadatos de geonode:maiz_grano_7b9975c6 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_maiz_grano_7b9975c6/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Maiz grano"
    alt_label:
      - "geonode:maiz_grano_7b9975c6"
      - "geodatosbolivia_planificacion_geobolivia_geonode_maiz_grano_7b9975c6"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_maiz_grano_7b9975c6/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5227490
      sha256: "2179e49f6ba9e3fe517c0cc27a74d619322a5b266bcd2775ac19295bd8a3a562"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_maiz_grano_7b9975c6/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 16478364
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_maiz_grano_7b9975c6/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 947226
      sha256: "08f86ce26dcec90535ed4dec59b0879b6797d554e247703ca7c429ad4872bf0b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_maiz_grano_7b9975c6/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_maiz_grano_7b9975c6/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_maiz_grano_7b9975c6/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.575003, -22.880069, -57.454643, -9.66952]
---

# Maiz grano

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:maiz_grano_7b9975c6`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_maiz_grano_7b9975c6`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_maiz_grano_7b9975c6)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 198
- **Extensión WGS84:** `[-69.575003, -22.880069, -57.454643, -9.66952]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_maiz_grano_7b9975c6/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_maiz_grano_7b9975c6) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_maiz_grano_7b9975c6`).
[^metadata]: Metadatos de geonode:maiz_grano_7b9975c6 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_maiz_grano_7b9975c6/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_maiz_grano_7b9975c6/datapackage.json`).
