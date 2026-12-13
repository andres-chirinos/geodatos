---
type: "Dataset"
title: "Mapa de aptitud geológica del Municipio de La Paz, 2013"
description: "El mapa muestra información espacial sobre las características de aptitud geológica, en donde se identifica las condiciones favorables y desfavorables en cuanto a la susceptibilidad en términos geológicos que tiene el municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desar…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_aptitud_geologica"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_aptitud_geologica)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aptitud_geologica/metadata.json"
    title: "Metadatos de geonode:aptitud_geologica en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aptitud_geologica/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de aptitud geológica del Municipio de La Paz, 2013"
    alt_label:
      - "geonode:aptitud_geologica"
      - "geodatosbolivia_presidencia_geobolivia_geonode_aptitud_geologica"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_aptitud_geologica/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1133778
      sha256: "51e920364593f74f473ae8f7a4201e080e4107a934a7a090e4c3b5eb4caeedad"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_aptitud_geologica/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3935567
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_aptitud_geologica/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 543547
      sha256: "cb9ac68142d3634ab519d256e5f29027f3d504f8ea273ea41544498830f93982"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aptitud_geologica/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aptitud_geologica/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aptitud_geologica/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.18428, -16.656957, -68.026777, -16.444978]
---

# Mapa de aptitud geológica del Municipio de La Paz, 2013

El mapa muestra información espacial sobre las características de  aptitud geológica, en donde se identifica las condiciones favorables y desfavorables en cuanto a la susceptibilidad en términos geológicos que tiene el municipio de La Paz.   Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:aptitud_geologica`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_aptitud_geologica`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_aptitud_geologica)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1198
- **Extensión WGS84:** `[-68.18428, -16.656957, -68.026777, -16.444978]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aptitud_geologica/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_aptitud_geologica) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_aptitud_geologica`).
[^metadata]: Metadatos de geonode:aptitud_geologica en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aptitud_geologica/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aptitud_geologica/datapackage.json`).
