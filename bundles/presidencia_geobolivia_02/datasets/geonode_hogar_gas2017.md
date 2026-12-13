---
type: "Dataset"
title: "Hogares con Gas Natural y/o Licuado 2017, Bolivia"
description: "El mapa muestra el porcentaje de hogares que usan Gas Licuado y/o Gas Natural para cocinar, los departamentos con mayor porcentaje son: Santa Cruz, Cochabamba, La Paz, Tarija y Oruro, información elaborado por el Instituto Nacional de Estadística con información de las Encuestas de Hogares."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_hogar_gas2017"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_hogar_gas2017)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hogar_gas2017/metadata.json"
    title: "Metadatos de geonode:hogar_gas2017 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hogar_gas2017/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Hogares con Gas Natural y/o Licuado 2017, Bolivia"
    alt_label:
      - "geonode:hogar_gas2017"
      - "geodatosbolivia_presidencia_geobolivia_geonode_hogar_gas2017"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_hogar_gas2017/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2012277
      sha256: "897d7d5d1e0092bd8722177e2d73c158d7b30338ab519885b464c10eba658488"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_hogar_gas2017/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4248421
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_hogar_gas2017/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 180325
      sha256: "0d0dd35ff95259a457c251a80e2bfff6288715e1bdc36811acd766ed6f86c81b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hogar_gas2017/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hogar_gas2017/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hogar_gas2017/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Hogares con Gas Natural y/o Licuado 2017, Bolivia

El mapa muestra el porcentaje de hogares que usan Gas Licuado y/o Gas Natural para cocinar, los departamentos con mayor porcentaje son: Santa Cruz, Cochabamba, La Paz, Tarija y Oruro, información elaborado por el Instituto Nacional de Estadística con información de las Encuestas de Hogares.

## Ficha técnica

- **Capa original:** `geonode:hogar_gas2017`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_hogar_gas2017`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_hogar_gas2017)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hogar_gas2017/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_hogar_gas2017) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_hogar_gas2017`).
[^metadata]: Metadatos de geonode:hogar_gas2017 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hogar_gas2017/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hogar_gas2017/datapackage.json`).
