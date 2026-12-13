---
type: "Dataset"
title: "Zonas Ciudad de La Paz_ Bolivia 2020"
description: "Información geográfica de las zonas que conforman la ciudad de Nuestra Señora de La Paz, aproximadamente 188 zonas delimitas de forma referencial, información obtenida por el Gobierno Autónomo Municipal de La Paz en fecha 20 octubre del 2020"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_zonas_gamlp_2019"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_zonas_gamlp_2019)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zonas_gamlp_2019/metadata.json"
    title: "Metadatos de geonode:zonas_gamlp_2019 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zonas_gamlp_2019/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Zonas Ciudad de La Paz_ Bolivia 2020"
    alt_label:
      - "geonode:zonas_gamlp_2019"
      - "geodatosbolivia_presidencia_geobolivia_geonode_zonas_gamlp_2019"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_zonas_gamlp_2019/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 232805
      sha256: "bed8db4d6d07982d6e81fac6f37746c4e3035ddf6cbd0ec60b46ebc4b968cacf"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_zonas_gamlp_2019/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 672319
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_zonas_gamlp_2019/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 136268
      sha256: "ef19ade83f10fc2af430b2937a9b589353f8ebcacc198625f58906773cbb55f8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zonas_gamlp_2019/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zonas_gamlp_2019/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zonas_gamlp_2019/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.17166, -16.61701, -68.021067, -16.434466]
---

# Zonas Ciudad de La Paz_ Bolivia 2020

Información geográfica de las zonas que conforman la ciudad de Nuestra Señora de La Paz, aproximadamente 188 zonas delimitas de forma referencial, información obtenida por el Gobierno Autónomo Municipal de La Paz en fecha 20 octubre del 2020

## Ficha técnica

- **Capa original:** `geonode:zonas_gamlp_2019`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_zonas_gamlp_2019`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_zonas_gamlp_2019)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 188
- **Extensión WGS84:** `[-68.17166, -16.61701, -68.021067, -16.434466]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zonas_gamlp_2019/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_zonas_gamlp_2019) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_zonas_gamlp_2019`).
[^metadata]: Metadatos de geonode:zonas_gamlp_2019 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zonas_gamlp_2019/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zonas_gamlp_2019/datapackage.json`).
