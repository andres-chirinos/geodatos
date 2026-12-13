---
type: "Dataset"
title: "Suessenguthiawenzelii"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_suessenguthiawenzelii_f85bdd38"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_suessenguthiawenzelii_f85bdd38)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_suessenguthiawenzelii_f85bdd38/metadata.json"
    title: "Metadatos de geonode:suessenguthiawenzelii_f85bdd38 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_suessenguthiawenzelii_f85bdd38/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Suessenguthiawenzelii"
    alt_label:
      - "geonode:suessenguthiawenzelii_f85bdd38"
      - "geodatosbolivia_planificacion_geobolivia_geonode_suessenguthiawenzelii_f85bdd38"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_suessenguthiawenzelii_f85bdd38/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 18273
      sha256: "025572f4890232308d128fd46524a8790626016a7dca2305899bf8cb223a639d"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_suessenguthiawenzelii_f85bdd38/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 493698
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_suessenguthiawenzelii_f85bdd38/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 42323
      sha256: "48fbcbee22c9166203a48fbafc0331017a12f39e3836ef5c06b75647ba8ae6a4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_suessenguthiawenzelii_f85bdd38/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_suessenguthiawenzelii_f85bdd38/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_suessenguthiawenzelii_f85bdd38/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.458328, -15.899998, -66.574994, -13.616664]
---

# Suessenguthiawenzelii

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:suessenguthiawenzelii_f85bdd38`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_suessenguthiawenzelii_f85bdd38`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_suessenguthiawenzelii_f85bdd38)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 416
- **Extensión WGS84:** `[-68.458328, -15.899998, -66.574994, -13.616664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_suessenguthiawenzelii_f85bdd38/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_suessenguthiawenzelii_f85bdd38) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_suessenguthiawenzelii_f85bdd38`).
[^metadata]: Metadatos de geonode:suessenguthiawenzelii_f85bdd38 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_suessenguthiawenzelii_f85bdd38/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_suessenguthiawenzelii_f85bdd38/datapackage.json`).
