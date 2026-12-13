---
type: "Dataset"
title: "Producción de Café en el Departamento de La Paz"
description: "Las zonas de producción de este cultivo se ubican entre las zonas de la Amazonia y la zona de los Yungas del Norte del Departamento. La zona de mayor producción potencial se ubica al centro, norte y este de la zona de los Yungas del Norte. Los municipios de Caranavi, Teoponte, Irupana, Palos Blanco…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cafe_e24b61e6a0cd609dff22b2120fce694b_562bb8b9"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cafe_e24b61e6a0cd609dff22b2120fce694b_562bb8b9)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cafe_e24b61e6a0cd609dff22b2120fce694b_562bb8b9/metadata.json"
    title: "Metadatos de geonode:cafe_e24b61e6a0cd609dff22b2120fce694b_562bb8b9 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cafe_e24b61e6a0cd609dff22b2120fce694b_562bb8b9/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Café en el Departamento de La Paz"
    alt_label:
      - "geonode:cafe_e24b61e6a0cd609dff22b2120fce694b_562bb8b9"
      - "geodatosbolivia_planificacion_geobolivia_geonode_cafe_e24b61e6a0cd609dff22b2120fce694b_562bb8b9"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cafe_e24b61e6a0cd609dff22b2120fce694b_562bb8b9/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 611412
      sha256: "1280de144480669d6c73bdf2302f2f60e70ce1956768b0461155360a3458bba8"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cafe_e24b61e6a0cd609dff22b2120fce694b_562bb8b9/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1742119
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cafe_e24b61e6a0cd609dff22b2120fce694b_562bb8b9/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 108803
      sha256: "f859e881ed495d778626585c973834f43d1820b8c56735e8d166224507bca0d0"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cafe_e24b61e6a0cd609dff22b2120fce694b_562bb8b9/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cafe_e24b61e6a0cd609dff22b2120fce694b_562bb8b9/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cafe_e24b61e6a0cd609dff22b2120fce694b_562bb8b9/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.211963, -16.872532, -66.795423, -11.849681]
---

# Producción de Café en el Departamento de La Paz

Las zonas de producción de este cultivo se ubican entre las zonas de la Amazonia y la zona de los Yungas del Norte del Departamento. La zona de mayor producción potencial se ubica al centro, norte y este de la zona de los Yungas del Norte. Los municipios de Caranavi, Teoponte, Irupana, Palos Blancos, La Asunta, Apolo, Coripata, Coroico, Alto Beni, Cajuata, Guanay y Chulumani, representan a los municipios con mayor producción de Café, con 98 % del total. Sobresale la producción del municipio de Caranavi con datos muy significativos, haciendo individualmente el 65% de la producción total a nivel departamental.

## Ficha técnica

- **Capa original:** `geonode:cafe_e24b61e6a0cd609dff22b2120fce694b_562bb8b9`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_cafe_e24b61e6a0cd609dff22b2120fce694b_562bb8b9`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cafe_e24b61e6a0cd609dff22b2120fce694b_562bb8b9)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 23
- **Extensión WGS84:** `[-69.211963, -16.872532, -66.795423, -11.849681]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cafe_e24b61e6a0cd609dff22b2120fce694b_562bb8b9/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cafe_e24b61e6a0cd609dff22b2120fce694b_562bb8b9) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cafe_e24b61e6a0cd609dff22b2120fce694b_562bb8b9`).
[^metadata]: Metadatos de geonode:cafe_e24b61e6a0cd609dff22b2120fce694b_562bb8b9 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cafe_e24b61e6a0cd609dff22b2120fce694b_562bb8b9/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cafe_e24b61e6a0cd609dff22b2120fce694b_562bb8b9/datapackage.json`).
