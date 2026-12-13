---
type: "Dataset"
title: "Mapa de zonas afectadas por granizo_ 2002"
description: "Este mapa temático presenta cinco clases de ocurrencia de granizada que están en relación con el numero de días promedio por año en el que se presenta este fenómeno atmosférico reportados por las diferentes estaciones meteorológicas. Elaborado por la Unidad de Ordenamiento Territorial del Ministeri…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_diascongranizo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_diascongranizo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_diascongranizo/metadata.json"
    title: "Metadatos de geonode:diascongranizo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_diascongranizo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de zonas afectadas por granizo_ 2002"
    alt_label:
      - "geonode:diascongranizo"
      - "geodatosbolivia_presidencia_geobolivia_geonode_diascongranizo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_diascongranizo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8036987
      sha256: "ddc48bea40736ecfc9a23cdc7ea1fcdb9ce072acb613a0fcfc8fd373c0b5bfee"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_diascongranizo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 22699711
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_diascongranizo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2276259
      sha256: "6967c0d6651e62ae3ed86d98083513ecb4da8f83002513ec177575713fe9d050"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_diascongranizo/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_diascongranizo/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_diascongranizo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.659739, -22.907936, -57.486783, -9.648292]
---

# Mapa de zonas afectadas por granizo_ 2002

Este mapa temático presenta cinco clases de ocurrencia de granizada que están en relación con el numero de días promedio por año en el que se presenta este fenómeno atmosférico reportados por las diferentes estaciones meteorológicas. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo en el año 2003 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:diascongranizo`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_diascongranizo`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_diascongranizo)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4204
- **Extensión WGS84:** `[-69.659739, -22.907936, -57.486783, -9.648292]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_diascongranizo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_diascongranizo) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_diascongranizo`).
[^metadata]: Metadatos de geonode:diascongranizo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_diascongranizo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_diascongranizo/datapackage.json`).
