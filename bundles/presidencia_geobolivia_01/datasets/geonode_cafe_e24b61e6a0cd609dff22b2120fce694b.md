---
type: "Dataset"
title: "Producción de Café en el Departamento de La Paz"
description: "Las zonas de producción de este cultivo se ubican entre las zonas de la Amazonia y la zona de los Yungas del Norte del Departamento. La zona de mayor producción potencial se ubica al centro, norte y este de la zona de los Yungas del Norte. Los municipios de Caranavi, Teoponte, Irupana, Palos Blanco…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cafe_e24b61e6a0cd609dff22b2120fce694b"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cafe_e24b61e6a0cd609dff22b2120fce694b)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cafe_e24b61e6a0cd609dff22b2120fce694b/metadata.json"
    title: "Metadatos de geonode:cafe_e24b61e6a0cd609dff22b2120fce694b en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cafe_e24b61e6a0cd609dff22b2120fce694b/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Café en el Departamento de La Paz"
    alt_label:
      - "geonode:cafe_e24b61e6a0cd609dff22b2120fce694b"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cafe_e24b61e6a0cd609dff22b2120fce694b"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cafe_e24b61e6a0cd609dff22b2120fce694b/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 717349
      sha256: "8c7df9378c9603a247b3822a0836d6033f0d81dbfd3acb45808bef90723eaaed"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cafe_e24b61e6a0cd609dff22b2120fce694b/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1741806
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cafe_e24b61e6a0cd609dff22b2120fce694b/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 108803
      sha256: "f859e881ed495d778626585c973834f43d1820b8c56735e8d166224507bca0d0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cafe_e24b61e6a0cd609dff22b2120fce694b/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cafe_e24b61e6a0cd609dff22b2120fce694b/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cafe_e24b61e6a0cd609dff22b2120fce694b/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.211963, -16.872532, -66.795423, -11.849681]
---

# Producción de Café en el Departamento de La Paz

Las zonas de producción de este cultivo se ubican entre las zonas de la Amazonia y la zona de los Yungas del Norte del Departamento. La zona de mayor producción potencial se ubica al centro, norte y este de la zona de los Yungas del Norte. Los municipios de Caranavi, Teoponte, Irupana, Palos Blancos, La Asunta, Apolo, Coripata, Coroico, Alto Beni, Cajuata, Guanay y Chulumani, representan a los municipios con mayor producción de Café, con 98 % del total. Sobresale la producción del municipio de Caranavi con datos muy significativos, haciendo individualmente el 65% de la producción total a nivel departamental.

## Ficha técnica

- **Capa original:** `geonode:cafe_e24b61e6a0cd609dff22b2120fce694b`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cafe_e24b61e6a0cd609dff22b2120fce694b`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cafe_e24b61e6a0cd609dff22b2120fce694b)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 23
- **Extensión WGS84:** `[-69.211963, -16.872532, -66.795423, -11.849681]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cafe_e24b61e6a0cd609dff22b2120fce694b/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cafe_e24b61e6a0cd609dff22b2120fce694b) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cafe_e24b61e6a0cd609dff22b2120fce694b`).
[^metadata]: Metadatos de geonode:cafe_e24b61e6a0cd609dff22b2120fce694b en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cafe_e24b61e6a0cd609dff22b2120fce694b/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cafe_e24b61e6a0cd609dff22b2120fce694b/datapackage.json`).
