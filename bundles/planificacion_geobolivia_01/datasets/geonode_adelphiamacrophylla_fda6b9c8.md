---
type: "Dataset"
title: "Adelphiamacrophylla"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_adelphiamacrophylla_fda6b9c8"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_adelphiamacrophylla_fda6b9c8)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_adelphiamacrophylla_fda6b9c8/metadata.json"
    title: "Metadatos de geonode:adelphiamacrophylla_fda6b9c8 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_adelphiamacrophylla_fda6b9c8/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Adelphiamacrophylla"
    alt_label:
      - "geonode:adelphiamacrophylla_fda6b9c8"
      - "geodatosbolivia_planificacion_geobolivia_geonode_adelphiamacrophylla_fda6b9c8"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_adelphiamacrophylla_fda6b9c8/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 17753
      sha256: "d5c2baaacf923cf8c1423d5f2eb8d1fc6100f1315ffc95a0f25299a49c91d997"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_adelphiamacrophylla_fda6b9c8/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 438210
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_adelphiamacrophylla_fda6b9c8/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 42472
      sha256: "5f36d9e0b1c9f4d3cec72395271fb10100d5f67848ba270d66b480fe9a77f551"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_adelphiamacrophylla_fda6b9c8/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_adelphiamacrophylla_fda6b9c8/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_adelphiamacrophylla_fda6b9c8/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.624994, -14.508331, -67.158327, -12.158331]
---

# Adelphiamacrophylla

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:adelphiamacrophylla_fda6b9c8`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_adelphiamacrophylla_fda6b9c8`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_adelphiamacrophylla_fda6b9c8)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 444
- **Extensión WGS84:** `[-69.624994, -14.508331, -67.158327, -12.158331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_adelphiamacrophylla_fda6b9c8/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_adelphiamacrophylla_fda6b9c8) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_adelphiamacrophylla_fda6b9c8`).
[^metadata]: Metadatos de geonode:adelphiamacrophylla_fda6b9c8 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_adelphiamacrophylla_fda6b9c8/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_adelphiamacrophylla_fda6b9c8/datapackage.json`).
