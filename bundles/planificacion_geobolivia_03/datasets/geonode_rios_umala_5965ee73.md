---
type: "Dataset"
title: "Ríos umala"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_rios_umala_5965ee73"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_rios_umala_5965ee73)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_umala_5965ee73/metadata.json"
    title: "Metadatos de geonode:rios_umala_5965ee73 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_umala_5965ee73/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ríos umala"
    alt_label:
      - "geonode:rios_umala_5965ee73"
      - "geodatosbolivia_planificacion_geobolivia_geonode_rios_umala_5965ee73"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_rios_umala_5965ee73/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 14812
      sha256: "b3593982ce8dcdec94d5cfcda2f6524171a8d675ac6b9424e9178276858bbd80"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_rios_umala_5965ee73/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 31805
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_rios_umala_5965ee73/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 37122
      sha256: "fea58086114a424e5e4904cd25637db21af9b281ee590495610496be40856edf"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_umala_5965ee73/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_umala_5965ee73/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_umala_5965ee73/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.183057, -17.556275, -67.771258, -17.260849]
---

# Ríos umala

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:rios_umala_5965ee73`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_rios_umala_5965ee73`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_rios_umala_5965ee73)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 15
- **Extensión WGS84:** `[-68.183057, -17.556275, -67.771258, -17.260849]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_umala_5965ee73/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_rios_umala_5965ee73) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_rios_umala_5965ee73`).
[^metadata]: Metadatos de geonode:rios_umala_5965ee73 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_umala_5965ee73/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_umala_5965ee73/datapackage.json`).
