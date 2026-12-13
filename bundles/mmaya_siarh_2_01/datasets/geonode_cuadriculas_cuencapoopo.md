---
type: "Dataset"
title: "Plan Director Cuenca Lago Poopó -Concesiones Mineras Cuadriculas"
description: "PDCLP (Plan Director de la Cuenca Lago Poopó). Muestra la ubicación y la información relevante de Concesiones Mineras Cuadriculas en el marco del Plan Director de la Cuenca del Lago Poopó."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cuadriculas_cuencapoopo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_cuadriculas_cuencapoopo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuadriculas_cuencapoopo/metadata.json"
    title: "Metadatos de geonode:cuadriculas_cuencapoopo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuadriculas_cuencapoopo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Lago Poopó -Concesiones Mineras Cuadriculas"
    alt_label:
      - "geonode:cuadriculas_cuencapoopo"
      - "geodatosbolivia_mmaya_siarh_2_geonode_cuadriculas_cuencapoopo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cuadriculas_cuencapoopo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 69680
      sha256: "cbbe2af55df114639534e4fedd3b2472b07bfde51720b41d8938fbdff6e4209c"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cuadriculas_cuencapoopo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 261595
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cuadriculas_cuencapoopo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 59977
      sha256: "3377544171ba660d4c9896841073dfc6ab532431794b3569bab5adc676e90b38"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuadriculas_cuencapoopo/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuadriculas_cuencapoopo/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuadriculas_cuencapoopo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.857799, -19.922059, -66.373848, -17.146245]
---

# Plan Director Cuenca Lago Poopó -Concesiones Mineras Cuadriculas

PDCLP (Plan Director de la Cuenca Lago Poopó). Muestra la ubicación y la información relevante de Concesiones Mineras Cuadriculas en el marco del Plan Director de la Cuenca del Lago Poopó.

## Ficha técnica

- **Capa original:** `geonode:cuadriculas_cuencapoopo`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_cuadriculas_cuencapoopo`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cuadriculas_cuencapoopo)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 314
- **Extensión WGS84:** `[-67.857799, -19.922059, -66.373848, -17.146245]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuadriculas_cuencapoopo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_cuadriculas_cuencapoopo) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cuadriculas_cuencapoopo`).
[^metadata]: Metadatos de geonode:cuadriculas_cuencapoopo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuadriculas_cuencapoopo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuadriculas_cuencapoopo/datapackage.json`).
