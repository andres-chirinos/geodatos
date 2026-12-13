---
type: "Dataset"
title: "Bancos de sangre y servicios de transfusión (2016)"
description: "Información geoespacial de la ubicación de los bancos de sangres y servicios de transfusión sanguínea a nivel nacional, se describe el nombre del recinto, la tipología y el sistema al que pertenece. Elaborado por el Ministerio Salud, con datos actualizados a febrero de 2016."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_banco_sangre_tranfusion_102015_fd333dcc"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_banco_sangre_tranfusion_102015_fd333dcc)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_banco_sangre_tranfusion_102015_fd333dcc/metadata.json"
    title: "Metadatos de geonode:banco_sangre_tranfusion_102015_fd333dcc en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_banco_sangre_tranfusion_102015_fd333dcc/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Bancos de sangre y servicios de transfusión (2016)"
    alt_label:
      - "geonode:banco_sangre_tranfusion_102015_fd333dcc"
      - "geodatosbolivia_planificacion_geobolivia_geonode_banco_sangre_tranfusion_102015_fd333dcc"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_banco_sangre_tranfusion_102015_fd333dcc/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9795
      sha256: "9670d08de4177d15ffbb59eb325899b0a7ffd484a0c7245f93762036a3895c4b"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_banco_sangre_tranfusion_102015_fd333dcc/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 32319
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_banco_sangre_tranfusion_102015_fd333dcc/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24027
      sha256: "670a1c065e361b64d89c103f23e348a1a51d6baa18eaccf2c9e312ba81e878d1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_banco_sangre_tranfusion_102015_fd333dcc/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_banco_sangre_tranfusion_102015_fd333dcc/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_banco_sangre_tranfusion_102015_fd333dcc/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.767247, -22.732312, -62.614477, -11.004826]
---

# Bancos de sangre y servicios de transfusión (2016)

Información geoespacial de la ubicación de los bancos de sangres y servicios de transfusión sanguínea a nivel nacional, se describe el nombre del recinto, la tipología y el sistema al que pertenece. Elaborado por el Ministerio Salud, con datos actualizados a febrero de 2016.

## Ficha técnica

- **Capa original:** `geonode:banco_sangre_tranfusion_102015_fd333dcc`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_banco_sangre_tranfusion_102015_fd333dcc`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_banco_sangre_tranfusion_102015_fd333dcc)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 90
- **Extensión WGS84:** `[-68.767247, -22.732312, -62.614477, -11.004826]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_banco_sangre_tranfusion_102015_fd333dcc/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_banco_sangre_tranfusion_102015_fd333dcc) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_banco_sangre_tranfusion_102015_fd333dcc`).
[^metadata]: Metadatos de geonode:banco_sangre_tranfusion_102015_fd333dcc en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_banco_sangre_tranfusion_102015_fd333dcc/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_banco_sangre_tranfusion_102015_fd333dcc/datapackage.json`).
