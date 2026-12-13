---
type: "Dataset"
title: "Mapa de Viviendas Concluidas por Departamento Gestión 2018_ Bolivia"
description: "Este mapa identifica un total de 23.031 viviendas concluidas por departamento en la gestión 2018, en el territorio nacional, mejorando la calidad de vida de la población boliviana. Las soluciones habitacionales son: La Paz 5.021, Santa Cruz 4.185, Cochabamba 4.073, Potosi 2.559, Oruro 1.928, Chuqui…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_viviendas_dpto_aev_2018"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_viviendas_dpto_aev_2018)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_viviendas_dpto_aev_2018/metadata.json"
    title: "Metadatos de geonode:viviendas_dpto_aev_2018 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_viviendas_dpto_aev_2018/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Viviendas Concluidas por Departamento Gestión 2018_ Bolivia"
    alt_label:
      - "geonode:viviendas_dpto_aev_2018"
      - "geodatosbolivia_presidencia_geobolivia_geonode_viviendas_dpto_aev_2018"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_viviendas_dpto_aev_2018/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4139458
      sha256: "100bdb4e84a70f5fddd1b4d2edfa132240002f36d89533a4bf6d6daf9a93d9c5"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_viviendas_dpto_aev_2018/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9084176
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_viviendas_dpto_aev_2018/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 453746
      sha256: "3d7355f046e7f4ec4b0c77e5296422cf4ae2d2ac24e6f579f7b1db37f2e7c10a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_viviendas_dpto_aev_2018/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_viviendas_dpto_aev_2018/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_viviendas_dpto_aev_2018/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644827, -22.906568, -57.454433, -9.669633]
---

# Mapa de Viviendas Concluidas por Departamento Gestión 2018_ Bolivia

Este mapa identifica un total de 23.031 viviendas concluidas por departamento en la gestión 2018, en el territorio nacional, mejorando la calidad de vida de la población boliviana. Las soluciones habitacionales son: La Paz 5.021, Santa Cruz 4.185, Cochabamba 4.073, Potosi 2.559, Oruro 1.928, Chuquisaca 1.790, Tarija 1.376, Beni 1.096 y Pando 1.003. Dato de la Agencia Estatal de Viviendas a diciembre 2018.

## Ficha técnica

- **Capa original:** `geonode:viviendas_dpto_aev_2018`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_viviendas_dpto_aev_2018`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_viviendas_dpto_aev_2018)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14
- **Extensión WGS84:** `[-69.644827, -22.906568, -57.454433, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_viviendas_dpto_aev_2018/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_viviendas_dpto_aev_2018) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_viviendas_dpto_aev_2018`).
[^metadata]: Metadatos de geonode:viviendas_dpto_aev_2018 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_viviendas_dpto_aev_2018/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_viviendas_dpto_aev_2018/datapackage.json`).
