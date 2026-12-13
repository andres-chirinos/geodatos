---
type: "Dataset"
title: "Layer 2022 iccom acceso"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_layer_2022_iccom_acceso_758017b8"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_layer_2022_iccom_acceso_758017b8)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_2022_iccom_acceso_758017b8/metadata.json"
    title: "Metadatos de geonode:layer_2022_iccom_acceso_758017b8 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_2022_iccom_acceso_758017b8/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Layer 2022 iccom acceso"
    alt_label:
      - "geonode:layer_2022_iccom_acceso_758017b8"
      - "geodatosbolivia_planificacion_geobolivia_geonode_layer_2022_iccom_acceso_758017b8"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_layer_2022_iccom_acceso_758017b8/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1640507
      sha256: "c377b2dec6f8b853fa906483f5d1f27e7773cd59c0135bbf4ec7ed822fb701b3"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_layer_2022_iccom_acceso_758017b8/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 18963955
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_layer_2022_iccom_acceso_758017b8/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 861092
      sha256: "a68c185d9e97f1ce7a6cd52e6c5b656bc6b5c85ce203261b0490ffa5a4038ccf"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_2022_iccom_acceso_758017b8/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_2022_iccom_acceso_758017b8/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_2022_iccom_acceso_758017b8/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.555676, -22.851619, -57.564322, -9.678153]
---

# Layer 2022 iccom acceso

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:layer_2022_iccom_acceso_758017b8`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_layer_2022_iccom_acceso_758017b8`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_layer_2022_iccom_acceso_758017b8)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 44786
- **Extensión WGS84:** `[-69.555676, -22.851619, -57.564322, -9.678153]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_2022_iccom_acceso_758017b8/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_layer_2022_iccom_acceso_758017b8) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_layer_2022_iccom_acceso_758017b8`).
[^metadata]: Metadatos de geonode:layer_2022_iccom_acceso_758017b8 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_2022_iccom_acceso_758017b8/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_2022_iccom_acceso_758017b8/datapackage.json`).
