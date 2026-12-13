---
type: "Dataset"
title: "Localización del Cerro Cota – Festividad Virgen de Urkupiña, Cochabamba Bolivia 2019"
description: "El mapa muestra la ubicación del Cerro de Cota en el municipio de Quillacollo departamento de Cochabamba, este lugar es el principal centro de peregrinación de los devotos de la Virgen de Urkupiña que en su mayoría llegan luego caminar 13 kilómetros desde la plaza 14 de septiembre de Cochabamba has…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cerro_cota_quillacollo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cerro_cota_quillacollo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cerro_cota_quillacollo/metadata.json"
    title: "Metadatos de geonode:cerro_cota_quillacollo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cerro_cota_quillacollo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización del Cerro Cota – Festividad Virgen de Urkupiña, Cochabamba Bolivia 2019"
    alt_label:
      - "geonode:cerro_cota_quillacollo"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cerro_cota_quillacollo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cerro_cota_quillacollo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2232
      sha256: "6747a7a0da4f7fdc456f44cf3bf13e722c76357d72503f5e05312cae11e5dd0d"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cerro_cota_quillacollo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 527
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cerro_cota_quillacollo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 16685
      sha256: "451faaa269977c212bdc1af53278bf7a9deb9057e17fe8ffbc212781368d3e46"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cerro_cota_quillacollo/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cerro_cota_quillacollo/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cerro_cota_quillacollo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.28424, -17.424003, -66.28424, -17.424003]
---

# Localización del Cerro Cota – Festividad Virgen de Urkupiña, Cochabamba Bolivia 2019

El mapa muestra la ubicación del Cerro de Cota en el municipio de Quillacollo departamento de Cochabamba, este lugar es el principal centro de peregrinación de los devotos de la Virgen de Urkupiña que en su mayoría llegan luego caminar 13 kilómetros desde la plaza 14 de septiembre de Cochabamba hasta el calvario en el cerro de Cota, donde recibe a cientos devotos de la Virgen, acá se realiza el rito de la extracción de piedras, que —según la tradición— simbolizan el pedido que se hace a la Madre Tierra o Pachamama para lograr prosperidad, la bonanza depende del tamaño de roca que se saque con golpes de combo y del esfuerzo que se emplee en esta actividad, luego de este rito, los feligreses también acuden al santuario de Urkupiña para hacer bendecir sus piedras con los sacerdotes. Información obtenida del Gobierno Autónomo Municipal de Quillacollo a fecha 15 de agosto del 2019.

## Ficha técnica

- **Capa original:** `geonode:cerro_cota_quillacollo`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cerro_cota_quillacollo`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cerro_cota_quillacollo)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-66.28424, -17.424003, -66.28424, -17.424003]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cerro_cota_quillacollo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cerro_cota_quillacollo) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cerro_cota_quillacollo`).
[^metadata]: Metadatos de geonode:cerro_cota_quillacollo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cerro_cota_quillacollo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cerro_cota_quillacollo/datapackage.json`).
