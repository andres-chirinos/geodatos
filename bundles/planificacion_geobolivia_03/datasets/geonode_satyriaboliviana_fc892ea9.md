---
type: "Dataset"
title: "Satyriaboliviana"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_satyriaboliviana_fc892ea9"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_satyriaboliviana_fc892ea9)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_satyriaboliviana_fc892ea9/metadata.json"
    title: "Metadatos de geonode:satyriaboliviana_fc892ea9 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_satyriaboliviana_fc892ea9/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Satyriaboliviana"
    alt_label:
      - "geonode:satyriaboliviana_fc892ea9"
      - "geodatosbolivia_planificacion_geobolivia_geonode_satyriaboliviana_fc892ea9"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_satyriaboliviana_fc892ea9/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 23305
      sha256: "48588e1ba759187a5f72e5f84f32e07d603885b169958bfb35bee38cfd32ed50"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_satyriaboliviana_fc892ea9/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 662754
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_satyriaboliviana_fc892ea9/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 44659
      sha256: "7b972a7f00b4e8d88d45463624f2c9213c9eda58fec2ba42aa7d8781f9dad2df"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_satyriaboliviana_fc892ea9/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_satyriaboliviana_fc892ea9/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_satyriaboliviana_fc892ea9/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.058328, -17.974998, -63.966661, -14.216664]
---

# Satyriaboliviana

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:satyriaboliviana_fc892ea9`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_satyriaboliviana_fc892ea9`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_satyriaboliviana_fc892ea9)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 404
- **Extensión WGS84:** `[-69.058328, -17.974998, -63.966661, -14.216664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_satyriaboliviana_fc892ea9/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_satyriaboliviana_fc892ea9) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_satyriaboliviana_fc892ea9`).
[^metadata]: Metadatos de geonode:satyriaboliviana_fc892ea9 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_satyriaboliviana_fc892ea9/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_satyriaboliviana_fc892ea9/datapackage.json`).
