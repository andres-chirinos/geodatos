---
type: "Dataset"
title: "Escarpe de Deslizamiento Inferido en el Municipio de La Paz (2013)"
description: "Información geoespacial de la identificación del escarpe de deslizamiento inferido en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_escarpe_de_deslizamiento_inferidowgs84_5a8c011f"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_escarpe_de_deslizamiento_inferidowgs84_5a8c011f)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_escarpe_de_deslizamiento_inferidowgs84_5a8c011f/metadata.json"
    title: "Metadatos de geonode:escarpe_de_deslizamiento_inferidowgs84_5a8c011f en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_escarpe_de_deslizamiento_inferidowgs84_5a8c011f/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Escarpe de Deslizamiento Inferido en el Municipio de La Paz (2013)"
    alt_label:
      - "geonode:escarpe_de_deslizamiento_inferidowgs84_5a8c011f"
      - "geodatosbolivia_planificacion_geobolivia_geonode_escarpe_de_deslizamiento_inferidowgs84_5a8c011f"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_escarpe_de_deslizamiento_inferidowgs84_5a8c011f/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 57200
      sha256: "e3bb05dea3c1f2cfb55cd2e751a2023a021834ab2e8a009d202186b4903684f8"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_escarpe_de_deslizamiento_inferidowgs84_5a8c011f/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 199154
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_escarpe_de_deslizamiento_inferidowgs84_5a8c011f/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 34081
      sha256: "f0ea01917cc864cfc578f7799262e3165cccb20a321737fc0f9bdcd84694b09d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_escarpe_de_deslizamiento_inferidowgs84_5a8c011f/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_escarpe_de_deslizamiento_inferidowgs84_5a8c011f/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_escarpe_de_deslizamiento_inferidowgs84_5a8c011f/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.167793, -16.47795, -68.082293, -16.423784]
---

# Escarpe de Deslizamiento Inferido en el Municipio de La Paz (2013)

Información geoespacial de la identificación del escarpe de deslizamiento inferido en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:escarpe_de_deslizamiento_inferidowgs84_5a8c011f`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_escarpe_de_deslizamiento_inferidowgs84_5a8c011f`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_escarpe_de_deslizamiento_inferidowgs84_5a8c011f)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 181
- **Extensión WGS84:** `[-68.167793, -16.47795, -68.082293, -16.423784]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_escarpe_de_deslizamiento_inferidowgs84_5a8c011f/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_escarpe_de_deslizamiento_inferidowgs84_5a8c011f) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_escarpe_de_deslizamiento_inferidowgs84_5a8c011f`).
[^metadata]: Metadatos de geonode:escarpe_de_deslizamiento_inferidowgs84_5a8c011f en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_escarpe_de_deslizamiento_inferidowgs84_5a8c011f/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_escarpe_de_deslizamiento_inferidowgs84_5a8c011f/datapackage.json`).
