---
type: "Dataset"
title: "Amazonia"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_amazonia_1729a3fa"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_amazonia_1729a3fa)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amazonia_1729a3fa/metadata.json"
    title: "Metadatos de geonode:amazonia_1729a3fa en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amazonia_1729a3fa/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Amazonia"
    alt_label:
      - "geonode:amazonia_1729a3fa"
      - "geodatosbolivia_planificacion_geobolivia_geonode_amazonia_1729a3fa"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_amazonia_1729a3fa/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 38980
      sha256: "225add53176b8a44e8010fdf69ed0526b3caa2dcabdf9fba0bfe3afd1d5f3056"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_amazonia_1729a3fa/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 328324
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_amazonia_1729a3fa/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 48109
      sha256: "a28b2801da322eb06166f70c6f1355784148a316ce6e7426234fdaa1e3c060d5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amazonia_1729a3fa/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amazonia_1729a3fa/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amazonia_1729a3fa/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-79.699707, -20.493713, -50.017578, 5.371887]
---

# Amazonia

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:amazonia_1729a3fa`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_amazonia_1729a3fa`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_amazonia_1729a3fa)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-79.699707, -20.493713, -50.017578, 5.371887]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amazonia_1729a3fa/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_amazonia_1729a3fa) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_amazonia_1729a3fa`).
[^metadata]: Metadatos de geonode:amazonia_1729a3fa en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amazonia_1729a3fa/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amazonia_1729a3fa/datapackage.json`).
