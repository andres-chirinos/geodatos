---
type: "Dataset"
title: "layer_vehiculo_6sc8c"
description: "Capa vectorial infospie:layer_vehiculo_6sc8c de Sistema GeoInfo del Ministerio de Planificación archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geoinfo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vehiculo_6sc8c"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_vehiculo_6sc8c)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vehiculo_6sc8c/metadata.json"
    title: "Metadatos de infospie:layer_vehiculo_6sc8c en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vehiculo_6sc8c/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-27T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_vehiculo_6sc8c"
    alt_label:
      - "infospie:layer_vehiculo_6sc8c"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_vehiculo_6sc8c"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vehiculo_6sc8c/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1185614
      sha256: "2b052fe8e9d3f36683b6f08a15bdb4734f9d8d4b73ddf3455d0c582c27b1d8a0"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vehiculo_6sc8c/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6203487
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vehiculo_6sc8c/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 466012
      sha256: "e8ddb791e6adc3a5851be7c654a4adfdada8a1a7bb668ad152f9c8418667f61d"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geoinfo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vehiculo_6sc8c/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vehiculo_6sc8c/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vehiculo_6sc8c/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.604034, -22.85244, -57.682497, -9.790826]
---

# layer_vehiculo_6sc8c

Capa vectorial infospie:layer_vehiculo_6sc8c de Sistema GeoInfo del Ministerio de Planificación archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infospie:layer_vehiculo_6sc8c`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_vehiculo_6sc8c`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vehiculo_6sc8c)[^archive]
- **Fecha de archivado:** `2026-06-27`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 24125
- **Extensión WGS84:** `[-69.604034, -22.85244, -57.682497, -9.790826]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vehiculo_6sc8c/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_vehiculo_6sc8c) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vehiculo_6sc8c`).
[^metadata]: Metadatos de infospie:layer_vehiculo_6sc8c en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vehiculo_6sc8c/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vehiculo_6sc8c/datapackage.json`).
