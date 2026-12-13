---
type: "Dataset"
title: "Identificación de Viviendas Concluidas por Departamento Gestión 2016_ Bolivia"
description: "Este mapa identifica un total de 14.760 viviendas concluidas por departamento en la gestión 2016, en el territorio nacional, lo que mejora la calidad de vida de la población boliviana. Dato obtenido de la página web de la Agencia Estatal de Viviendas en fecha 30 de noviembre del 2017."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_viviendas_dpto2016"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_viviendas_dpto2016)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_viviendas_dpto2016/metadata.json"
    title: "Metadatos de geonode:viviendas_dpto2016 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_viviendas_dpto2016/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Identificación de Viviendas Concluidas por Departamento Gestión 2016_ Bolivia"
    alt_label:
      - "geonode:viviendas_dpto2016"
      - "geodatosbolivia_presidencia_geobolivia_geonode_viviendas_dpto2016"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_viviendas_dpto2016/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4139488
      sha256: "50ea200bbf6a4171856e24c3a4cf9498a3324a1a6761cd39a9cf9d2d06e4f9e4"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_viviendas_dpto2016/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9084183
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_viviendas_dpto2016/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 439577
      sha256: "4bbf12ba3b91f04aacf7d7b47dde25adfa8d112161ecc890b4921eb18c5a6c30"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_viviendas_dpto2016/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_viviendas_dpto2016/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_viviendas_dpto2016/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644827, -22.906568, -57.454433, -9.669633]
---

# Identificación de Viviendas Concluidas por Departamento Gestión 2016_ Bolivia

Este mapa identifica un total de 14.760 viviendas concluidas por departamento en la gestión 2016, en el territorio nacional, lo que mejora la calidad de vida de la población boliviana. Dato obtenido de la página web de la Agencia Estatal de Viviendas en fecha 30 de noviembre del 2017.

## Ficha técnica

- **Capa original:** `geonode:viviendas_dpto2016`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_viviendas_dpto2016`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_viviendas_dpto2016)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14
- **Extensión WGS84:** `[-69.644827, -22.906568, -57.454433, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_viviendas_dpto2016/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_viviendas_dpto2016) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_viviendas_dpto2016`).
[^metadata]: Metadatos de geonode:viviendas_dpto2016 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_viviendas_dpto2016/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_viviendas_dpto2016/datapackage.json`).
