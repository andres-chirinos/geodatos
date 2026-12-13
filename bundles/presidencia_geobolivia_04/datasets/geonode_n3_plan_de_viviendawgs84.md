---
type: "Dataset"
title: "Plan de Vivienda Ovejuyo en el Municipio de La Paz"
description: "El mapa presenta información de la localización del proyecto llevado a cabo por el Gobierno Autónomo Municipal de La Paz denominado Plan de Vivienda Ovejuyo. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_n3_plan_de_viviendawgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_n3_plan_de_viviendawgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_n3_plan_de_viviendawgs84/metadata.json"
    title: "Metadatos de geonode:n3_plan_de_viviendawgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_n3_plan_de_viviendawgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan de Vivienda Ovejuyo en el Municipio de La Paz"
    alt_label:
      - "geonode:n3_plan_de_viviendawgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_n3_plan_de_viviendawgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_n3_plan_de_viviendawgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2026
      sha256: "4bf2043961565ec71eeae69f6a8c5dba08033d82c5e10121634fb79a0c4a3e84"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_n3_plan_de_viviendawgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 458
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_n3_plan_de_viviendawgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 16685
      sha256: "336e95a11674da8a2401807698b90f5be9a3eea87003f7b2933c996dc226bb96"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_n3_plan_de_viviendawgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_n3_plan_de_viviendawgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_n3_plan_de_viviendawgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.039361, -16.533374, -68.039361, -16.533374]
---

# Plan de Vivienda Ovejuyo en el Municipio de La Paz

El mapa presenta información de la localización del proyecto llevado a cabo por el Gobierno Autónomo Municipal de La Paz denominado Plan de Vivienda Ovejuyo. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:n3_plan_de_viviendawgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_n3_plan_de_viviendawgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_n3_plan_de_viviendawgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.039361, -16.533374, -68.039361, -16.533374]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_n3_plan_de_viviendawgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_n3_plan_de_viviendawgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_n3_plan_de_viviendawgs84`).
[^metadata]: Metadatos de geonode:n3_plan_de_viviendawgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_n3_plan_de_viviendawgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_n3_plan_de_viviendawgs84/datapackage.json`).
