---
type: "Dataset"
title: "Límite Cuenca Río Mamoré, Bolivia 2019"
description: "El mapa muestra el límite del área de intervención de la Cuenca del Río Mamoré ubicada en los departamentos: Beni, Cochabamba, Santa Cruz, Potosí y Chuquisaca, con una superficie aproximada de 234.738,16 Km2, a escala 1:250.000. Esta Cuenca es parte de la Cuenca del Amazonas. Información obtenida d…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_limite_cuenca_rio_mamore"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_limite_cuenca_rio_mamore)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limite_cuenca_rio_mamore/metadata.json"
    title: "Metadatos de geonode:limite_cuenca_rio_mamore en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limite_cuenca_rio_mamore/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Límite Cuenca Río Mamoré, Bolivia 2019"
    alt_label:
      - "geonode:limite_cuenca_rio_mamore"
      - "geodatosbolivia_presidencia_geobolivia_geonode_limite_cuenca_rio_mamore"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_limite_cuenca_rio_mamore/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2026929
      sha256: "4568e38c6d16581bc1065fd58c1be12b98a111a770c71574ebe265c1ea9bf360"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_limite_cuenca_rio_mamore/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3907413
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_limite_cuenca_rio_mamore/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 117205
      sha256: "d49a6ef0335b929de57ca68d42f339351151eecdd74bb97a7116d6346470dda3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limite_cuenca_rio_mamore/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limite_cuenca_rio_mamore/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limite_cuenca_rio_mamore/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.495142, -20.100009, -62.472788, -11.824656]
---

# Límite Cuenca Río Mamoré, Bolivia 2019

El mapa muestra el límite del área de intervención de la Cuenca del Río Mamoré ubicada en los departamentos: Beni, Cochabamba, Santa Cruz, Potosí y Chuquisaca, con una superficie aproximada de 234.738,16 Km2, a escala 1:250.000. Esta Cuenca es parte de la Cuenca del Amazonas. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha enero del 2019.

## Ficha técnica

- **Capa original:** `geonode:limite_cuenca_rio_mamore`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_limite_cuenca_rio_mamore`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_limite_cuenca_rio_mamore)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-67.495142, -20.100009, -62.472788, -11.824656]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limite_cuenca_rio_mamore/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_limite_cuenca_rio_mamore) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_limite_cuenca_rio_mamore`).
[^metadata]: Metadatos de geonode:limite_cuenca_rio_mamore en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limite_cuenca_rio_mamore/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limite_cuenca_rio_mamore/datapackage.json`).
