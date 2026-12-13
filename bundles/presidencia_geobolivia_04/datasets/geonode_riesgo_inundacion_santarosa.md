---
type: "Dataset"
title: "riesgo_inundacion_santarosa"
description: "Capa vectorial geonode:riesgo_inundacion_santarosa de GeoBolivia en Presidencia archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_riesgo_inundacion_santarosa"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_riesgo_inundacion_santarosa)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgo_inundacion_santarosa/metadata.json"
    title: "Metadatos de geonode:riesgo_inundacion_santarosa en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgo_inundacion_santarosa/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "riesgo_inundacion_santarosa"
    alt_label:
      - "geonode:riesgo_inundacion_santarosa"
      - "geodatosbolivia_presidencia_geobolivia_geonode_riesgo_inundacion_santarosa"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_riesgo_inundacion_santarosa/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 66138
      sha256: "b26b217009329040317265661d65de66bc8485e99c9131510a7df14053e425f1"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_riesgo_inundacion_santarosa/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 121420
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_riesgo_inundacion_santarosa/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 32839
      sha256: "b2f540b1a738214a3a3ee867f368c5dc148ce6712c71fc4ad57e04e273ef3cac"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgo_inundacion_santarosa/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgo_inundacion_santarosa/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgo_inundacion_santarosa/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.415734, -17.137322, -63.600087, -16.022837]
---

# riesgo_inundacion_santarosa

Capa vectorial geonode:riesgo_inundacion_santarosa de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:riesgo_inundacion_santarosa`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_riesgo_inundacion_santarosa`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_riesgo_inundacion_santarosa)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-64.415734, -17.137322, -63.600087, -16.022837]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgo_inundacion_santarosa/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_riesgo_inundacion_santarosa) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_riesgo_inundacion_santarosa`).
[^metadata]: Metadatos de geonode:riesgo_inundacion_santarosa en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgo_inundacion_santarosa/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgo_inundacion_santarosa/datapackage.json`).
