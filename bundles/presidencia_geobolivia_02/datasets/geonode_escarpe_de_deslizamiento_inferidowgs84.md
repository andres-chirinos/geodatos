---
type: "Dataset"
title: "Mapa de Escarpe de Deslizamiento Inferido en el Municipio de La Paz"
description: "El mapa presnta información espacial de la identificación del escarpe de deslizamiento inferido en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_escarpe_de_deslizamiento_inferidowgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_escarpe_de_deslizamiento_inferidowgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_escarpe_de_deslizamiento_inferidowgs84/metadata.json"
    title: "Metadatos de geonode:escarpe_de_deslizamiento_inferidowgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_escarpe_de_deslizamiento_inferidowgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Escarpe de Deslizamiento Inferido en el Municipio de La Paz"
    alt_label:
      - "geonode:escarpe_de_deslizamiento_inferidowgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_escarpe_de_deslizamiento_inferidowgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_escarpe_de_deslizamiento_inferidowgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 74057
      sha256: "bcc314af59e694da510bd96cc3096c0f9efb1b0b883d629c961372a75b0cb870"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_escarpe_de_deslizamiento_inferidowgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 196547
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_escarpe_de_deslizamiento_inferidowgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 34081
      sha256: "f0ea01917cc864cfc578f7799262e3165cccb20a321737fc0f9bdcd84694b09d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_escarpe_de_deslizamiento_inferidowgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_escarpe_de_deslizamiento_inferidowgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_escarpe_de_deslizamiento_inferidowgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.167793, -16.47795, -68.082293, -16.423784]
---

# Mapa de Escarpe de Deslizamiento Inferido en el Municipio de La Paz

El mapa presnta información espacial de la identificación del escarpe de deslizamiento inferido en el Municipio de La Paz.  Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:escarpe_de_deslizamiento_inferidowgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_escarpe_de_deslizamiento_inferidowgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_escarpe_de_deslizamiento_inferidowgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 181
- **Extensión WGS84:** `[-68.167793, -16.47795, -68.082293, -16.423784]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_escarpe_de_deslizamiento_inferidowgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_escarpe_de_deslizamiento_inferidowgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_escarpe_de_deslizamiento_inferidowgs84`).
[^metadata]: Metadatos de geonode:escarpe_de_deslizamiento_inferidowgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_escarpe_de_deslizamiento_inferidowgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_escarpe_de_deslizamiento_inferidowgs84/datapackage.json`).
