---
type: "Dataset"
title: "Plan Director Cuenca Río Pampa Huari – Radiación Solar"
description: "PDCRPH (Plan Director de la Cuenca Rio Pampa Huari) Describe las variaciones meteorológicas de la radiación solar en la cuenca del rio pampa Huari, elaborado en base a datos disponibles de SENAMHI 2017. Valor en Kj/m2/dia: 15500 Kj/m2/dia, 16000 Kj/m2/dia, 16500 Kj/m2/dia., 1700 Kj/m2/dia, 17500 Kj…"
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_radiacion_anual"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_radiacion_anual)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_radiacion_anual/metadata.json"
    title: "Metadatos de geonode:radiacion_anual en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_radiacion_anual/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pampa Huari – Radiación Solar"
    alt_label:
      - "geonode:radiacion_anual"
      - "geodatosbolivia_mmaya_siarh_2_geonode_radiacion_anual"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_radiacion_anual/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 127710
      sha256: "3028208f12b095e974467c309aab8dca43ac4b853d370ccaba251f761fcd0b9c"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_radiacion_anual/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 418371
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_radiacion_anual/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 108447
      sha256: "6d4c4ae2ab1ee143efad3c7e2b168fb2eff28bd3f27dc3570debfcc6da6ba2c5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_radiacion_anual/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_radiacion_anual/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_radiacion_anual/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.187852, -19.734885, -65.63904, -19.294266]
---

# Plan Director Cuenca Río Pampa Huari – Radiación Solar

PDCRPH (Plan Director de la Cuenca Rio Pampa Huari) Describe las variaciones meteorológicas de la radiación solar en la cuenca del rio pampa Huari, elaborado en base a datos disponibles de SENAMHI 2017.

Valor en Kj/m2/dia:
15500 Kj/m2/dia, 16000 Kj/m2/dia, 16500 Kj/m2/dia., 1700 Kj/m2/dia, 17500 Kj/m2/dia, 18000 Kj/m2/dia., 18500 Kj/m2/dia.

## Ficha técnica

- **Capa original:** `geonode:radiacion_anual`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_radiacion_anual`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_radiacion_anual)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 73
- **Extensión WGS84:** `[-66.187852, -19.734885, -65.63904, -19.294266]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_radiacion_anual/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_radiacion_anual) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_radiacion_anual`).
[^metadata]: Metadatos de geonode:radiacion_anual en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_radiacion_anual/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_radiacion_anual/datapackage.json`).
