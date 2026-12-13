---
type: "Dataset"
title: "Brecha de género de la tasa de término neta de 6º de primaria del subsistema de educación regular por departamento_ 2012-2022"
description: "Información de la brecha de género en la tasa de termino a 6to de nivel primario, identificando a nivel departamental la diferencia entre la tasa de término bruta de la población de niñas y la tasa de término bruta de la población de niños. Elaborado por Ministerio de Educación y datos de población…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_br_sexo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_br_sexo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_br_sexo/metadata.json"
    title: "Metadatos de geonode:br_sexo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_br_sexo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Brecha de género de la tasa de término neta de 6º de primaria del subsistema de educación regular por departamento_ 2012-2022"
    alt_label:
      - "geonode:br_sexo"
      - "geodatosbolivia_presidencia_geobolivia_geonode_br_sexo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_br_sexo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2463349
      sha256: "ed7302ec64a7ea5e3b7f75c0b01a6c364ad1de28624e4e6ea3cd301276815db5"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_br_sexo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5069238
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_br_sexo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 217042
      sha256: "84f56377b0c120d13e3e692f44fca8c24950a57e7ab58168e91f3c5733d1356d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_br_sexo/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_br_sexo/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_br_sexo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644825, -22.906568, -57.454433, -9.669631]
---

# Brecha de género de la tasa de término neta de 6º de primaria del subsistema de educación regular por departamento_ 2012-2022

Información de la brecha de género en la tasa de termino a 6to de nivel primario, identificando a nivel departamental la diferencia entre la tasa de término bruta de la población de niñas y la tasa de término bruta de la población de niños. Elaborado por Ministerio de Educación y datos de población (Instituto Nacional de Estadística) del año 2012.

## Ficha técnica

- **Capa original:** `geonode:br_sexo`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_br_sexo`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_br_sexo)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.644825, -22.906568, -57.454433, -9.669631]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_br_sexo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_br_sexo) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_br_sexo`).
[^metadata]: Metadatos de geonode:br_sexo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_br_sexo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_br_sexo/datapackage.json`).
