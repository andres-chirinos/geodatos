---
type: "Dataset"
title: "Arveja"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_arveja_3c81ae20"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_arveja_3c81ae20)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_arveja_3c81ae20/metadata.json"
    title: "Metadatos de geonode:arveja_3c81ae20 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_arveja_3c81ae20/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Arveja"
    alt_label:
      - "geonode:arveja_3c81ae20"
      - "geodatosbolivia_planificacion_geobolivia_geonode_arveja_3c81ae20"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_arveja_3c81ae20/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2029420
      sha256: "0e2e4a568596419d7613d523a096434dfefe768db43e651cb74664f682dc2a9d"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_arveja_3c81ae20/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5345365
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_arveja_3c81ae20/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 279999
      sha256: "c360dfc542c8b31885eab18943dd9d52624652f79c156dd140c79d510e5325f1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_arveja_3c81ae20/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_arveja_3c81ae20/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_arveja_3c81ae20/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.212162, -22.346223, -63.485336, -14.78266]
---

# Arveja

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:arveja_3c81ae20`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_arveja_3c81ae20`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_arveja_3c81ae20)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 81
- **Extensión WGS84:** `[-69.212162, -22.346223, -63.485336, -14.78266]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_arveja_3c81ae20/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_arveja_3c81ae20) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_arveja_3c81ae20`).
[^metadata]: Metadatos de geonode:arveja_3c81ae20 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_arveja_3c81ae20/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_arveja_3c81ae20/datapackage.json`).
