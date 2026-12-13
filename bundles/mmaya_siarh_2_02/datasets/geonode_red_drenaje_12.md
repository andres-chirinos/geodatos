---
type: "Dataset"
title: "Plan Director Cuenca Río Rocha - Ríos Escala 50.000"
description: "PDCRR (Plan Director Cuenca Rio Rocha) Muestra la georreferenciación y la información relevante de la red hídrica del Plan Director de la Cuenca del Río Rocha."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mmaya_siarh_2"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_red_drenaje_12"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_red_drenaje_12)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_red_drenaje_12/metadata.json"
    title: "Metadatos de geonode:red_drenaje_12 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_red_drenaje_12/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Rocha - Ríos Escala 50.000"
    alt_label:
      - "geonode:red_drenaje_12"
      - "geodatosbolivia_mmaya_siarh_2_geonode_red_drenaje_12"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_red_drenaje_12/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7845457
      sha256: "1fdd362fc9caee7b03a00e895f0f021d64a2cbfcc9423ad45ba2c48f973d3259"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_red_drenaje_12/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 116480253
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_red_drenaje_12/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 11065014
      sha256: "6747e58b3d80c56d9152f8d4071b994b734f6df94d45b12bc9ccc92882a9b4dc"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mmaya_siarh_2.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_red_drenaje_12/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_red_drenaje_12/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_red_drenaje_12/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.53276, -17.865565, -65.581652, -17.235694]
---

# Plan Director Cuenca Río Rocha - Ríos Escala 50.000

PDCRR (Plan Director Cuenca Rio Rocha) Muestra la georreferenciación y la información relevante de la red hídrica del Plan Director de la Cuenca del Río Rocha.

## Ficha técnica

- **Capa original:** `geonode:red_drenaje_12`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_red_drenaje_12`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_red_drenaje_12)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 432932
- **Extensión WGS84:** `[-66.53276, -17.865565, -65.581652, -17.235694]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_red_drenaje_12/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_red_drenaje_12) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_red_drenaje_12`).
[^metadata]: Metadatos de geonode:red_drenaje_12 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_red_drenaje_12/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_red_drenaje_12/datapackage.json`).
