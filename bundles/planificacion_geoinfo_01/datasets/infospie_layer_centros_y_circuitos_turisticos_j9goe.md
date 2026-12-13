---
type: "Dataset"
title: "Centros y circuitos turísticos"
description: "El mapa presenta la ubicación de los centros turísticos y circuitos en territorio nacional."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_y_circuitos_turisticos_j9goe"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_y_circuitos_turisticos_j9goe)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_y_circuitos_turisticos_j9goe/metadata.json"
    title: "Metadatos de infospie:layer_centros_y_circuitos__turisticos_j9goe en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_y_circuitos_turisticos_j9goe/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Centros y circuitos turísticos"
    alt_label:
      - "infospie:layer_centros_y_circuitos__turisticos_j9goe"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_y_circuitos_turisticos_j9goe"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_y_circuitos_turisticos_j9goe/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5251
      sha256: "b357ee7d05d4fe4829c0eca18783f318789f2d778b74ff583f9b79bdf80b3319"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_y_circuitos_turisticos_j9goe/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10428
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_y_circuitos_turisticos_j9goe/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19973
      sha256: "2ac9b551cf22c0f319156c36422c5611854dc15cbb41ef0719ab3390d76c10eb"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_y_circuitos_turisticos_j9goe/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_y_circuitos_turisticos_j9goe/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_y_circuitos_turisticos_j9goe/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.17307, -21.87966, -63.46048, -11.01989]
---

# Centros y circuitos turísticos

El mapa presenta la ubicación de los centros turísticos y circuitos en territorio nacional.

## Ficha técnica

- **Capa original:** `infospie:layer_centros_y_circuitos__turisticos_j9goe`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_y_circuitos_turisticos_j9goe`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_y_circuitos_turisticos_j9goe)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 37
- **Extensión WGS84:** `[-69.17307, -21.87966, -63.46048, -11.01989]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_y_circuitos_turisticos_j9goe/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_y_circuitos_turisticos_j9goe) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_y_circuitos_turisticos_j9goe`).
[^metadata]: Metadatos de infospie:layer_centros_y_circuitos__turisticos_j9goe en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_y_circuitos_turisticos_j9goe/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_y_circuitos_turisticos_j9goe/datapackage.json`).
