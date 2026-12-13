---
type: "Dataset"
title: "Mapa de Viviendas Concluidas por Departamento Gestión 2013_ Bolivia"
description: "Este mapa identifica un total de 1.394 viviendas concluidas por departamento en la gestión 2013 en el territorio nacional, el departamento de La Paz tiene el mayor número de viviendas concluidas, este proyecto mejora la calidad de vida de la población boliviana. Fuente Agencia Estatal de Vivienda."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_viviendas_dpto2013"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_viviendas_dpto2013)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_viviendas_dpto2013/metadata.json"
    title: "Metadatos de geonode:viviendas_dpto2013 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_viviendas_dpto2013/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Viviendas Concluidas por Departamento Gestión 2013_ Bolivia"
    alt_label:
      - "geonode:viviendas_dpto2013"
      - "geodatosbolivia_presidencia_geobolivia_geonode_viviendas_dpto2013"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_viviendas_dpto2013/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4139478
      sha256: "da7890155c591c8a8280d9ca0878c2a33ca277cffaf619d706cf5377e4b2d49a"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_viviendas_dpto2013/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9084178
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_viviendas_dpto2013/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 437900
      sha256: "a422c9ebfc94d0bc91906597953ae699228ad62a3fa44301b70b67ee90fd4728"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_viviendas_dpto2013/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_viviendas_dpto2013/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_viviendas_dpto2013/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644827, -22.906568, -57.454433, -9.669633]
---

# Mapa de Viviendas Concluidas por Departamento Gestión 2013_ Bolivia

Este mapa identifica un total de 1.394 viviendas concluidas por departamento en la gestión 2013 en el territorio nacional, el departamento de La Paz tiene el mayor número de viviendas concluidas, este proyecto mejora la calidad de vida de la población boliviana. Fuente Agencia Estatal de Vivienda.

## Ficha técnica

- **Capa original:** `geonode:viviendas_dpto2013`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_viviendas_dpto2013`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_viviendas_dpto2013)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14
- **Extensión WGS84:** `[-69.644827, -22.906568, -57.454433, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_viviendas_dpto2013/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_viviendas_dpto2013) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_viviendas_dpto2013`).
[^metadata]: Metadatos de geonode:viviendas_dpto2013 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_viviendas_dpto2013/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_viviendas_dpto2013/datapackage.json`).
