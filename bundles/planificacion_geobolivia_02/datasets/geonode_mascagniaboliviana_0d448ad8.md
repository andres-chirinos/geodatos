---
type: "Dataset"
title: "Mascagniaboliviana"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mascagniaboliviana_0d448ad8"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mascagniaboliviana_0d448ad8)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mascagniaboliviana_0d448ad8/metadata.json"
    title: "Metadatos de geonode:mascagniaboliviana_0d448ad8 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mascagniaboliviana_0d448ad8/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mascagniaboliviana"
    alt_label:
      - "geonode:mascagniaboliviana_0d448ad8"
      - "geodatosbolivia_planificacion_geobolivia_geonode_mascagniaboliviana_0d448ad8"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mascagniaboliviana_0d448ad8/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2976
      sha256: "8808b8d75707b8c566dffc2517c6a2047b8c24393edd0486d3fd4b318ecd60e5"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mascagniaboliviana_0d448ad8/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3372
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mascagniaboliviana_0d448ad8/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18901
      sha256: "004a23e7dbd574a7b585f99f6c67489aaae22d1cc0640a608d0364a580b67dc8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mascagniaboliviana_0d448ad8/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mascagniaboliviana_0d448ad8/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mascagniaboliviana_0d448ad8/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.008327, -14.874998, -64.924994, -14.791664]
---

# Mascagniaboliviana

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:mascagniaboliviana_0d448ad8`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_mascagniaboliviana_0d448ad8`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mascagniaboliviana_0d448ad8)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-65.008327, -14.874998, -64.924994, -14.791664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mascagniaboliviana_0d448ad8/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mascagniaboliviana_0d448ad8) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mascagniaboliviana_0d448ad8`).
[^metadata]: Metadatos de geonode:mascagniaboliviana_0d448ad8 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mascagniaboliviana_0d448ad8/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mascagniaboliviana_0d448ad8/datapackage.json`).
