---
type: "Dataset"
title: "Plan Director Cuenca Río Tupiza - Ríos 50.000"
description: "PDCRT (Plan Director de la Cuenca Río Tupiza). Muestra la ubicación y la información relevante de los ríos a escala 1:50.000, en el marco del Plan Director de la Cuenca del Río Tupiza."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_tupiza_rios_50000"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_tupiza_rios_50000)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_tupiza_rios_50000/metadata.json"
    title: "Metadatos de geonode:tupiza_rios_50000 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_tupiza_rios_50000/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Tupiza - Ríos 50.000"
    alt_label:
      - "geonode:tupiza_rios_50000"
      - "geodatosbolivia_mmaya_siarh_2_geonode_tupiza_rios_50000"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_tupiza_rios_50000/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 638372
      sha256: "703b9c25a750528083d07f6fdd2a4e0e4a218605c61cb475b91a20babd81c99d"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_tupiza_rios_50000/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1473422
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_tupiza_rios_50000/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 160405
      sha256: "ff77887aefae68d7b47708cb695b2b2f250d76f91bafe1db2c6671ec054dd842"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_tupiza_rios_50000/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_tupiza_rios_50000/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_tupiza_rios_50000/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.313984, -21.518341, -65.664305, -21.063775]
---

# Plan Director Cuenca Río Tupiza - Ríos 50.000

PDCRT (Plan Director de la Cuenca Río Tupiza). Muestra la ubicación y la información relevante de los ríos a escala 1:50.000, en el marco del Plan Director de la Cuenca del Río Tupiza.

## Ficha técnica

- **Capa original:** `geonode:tupiza_rios_50000`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_tupiza_rios_50000`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_tupiza_rios_50000)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 973
- **Extensión WGS84:** `[-66.313984, -21.518341, -65.664305, -21.063775]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_tupiza_rios_50000/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_tupiza_rios_50000) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_tupiza_rios_50000`).
[^metadata]: Metadatos de geonode:tupiza_rios_50000 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_tupiza_rios_50000/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_tupiza_rios_50000/datapackage.json`).
