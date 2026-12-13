---
type: "Dataset"
title: "Carp ramsar"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_carp_ramsar_9b70816d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_carp_ramsar_9b70816d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_carp_ramsar_9b70816d/metadata.json"
    title: "Metadatos de geonode:carp_ramsar_9b70816d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_carp_ramsar_9b70816d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Carp ramsar"
    alt_label:
      - "geonode:carp_ramsar_9b70816d"
      - "geodatosbolivia_planificacion_geobolivia_geonode_carp_ramsar_9b70816d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_carp_ramsar_9b70816d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 44755
      sha256: "e0abf9f08403727e4281badf447c458852ea821b89291166c51cb3c97ae3942a"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_carp_ramsar_9b70816d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 90925
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_carp_ramsar_9b70816d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 54987
      sha256: "ccdca9bf6b26eee3ae84dfdbf2179b46da9be5a8a5f545d89e454d606bd6486f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_carp_ramsar_9b70816d/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_carp_ramsar_9b70816d/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_carp_ramsar_9b70816d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-61.827706, -20.165863, -57.454433, -16.262851]
---

# Carp ramsar

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:carp_ramsar_9b70816d`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_carp_ramsar_9b70816d`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_carp_ramsar_9b70816d)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-61.827706, -20.165863, -57.454433, -16.262851]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_carp_ramsar_9b70816d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_carp_ramsar_9b70816d) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_carp_ramsar_9b70816d`).
[^metadata]: Metadatos de geonode:carp_ramsar_9b70816d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_carp_ramsar_9b70816d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_carp_ramsar_9b70816d/datapackage.json`).
