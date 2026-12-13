---
type: "Dataset"
title: "Plan Director Cuenca Río Tupiza – Aptitud de Uso de la Tierra"
description: "PDCRT (Plan Director Cuenca Río Tupiza). Muestra la información relevante de Aptitud de Uso de la Tierra en la cuenca, en el marco del Plan Director de la Cuenca del Río Tupiza."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_aptitud_tierra"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_aptitud_tierra)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aptitud_tierra/metadata.json"
    title: "Metadatos de geonode:aptitud_tierra en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aptitud_tierra/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Tupiza – Aptitud de Uso de la Tierra"
    alt_label:
      - "geonode:aptitud_tierra"
      - "geodatosbolivia_mmaya_siarh_2_geonode_aptitud_tierra"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_aptitud_tierra/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 931454
      sha256: "bc5c95a610b8c4c1051adc78377af457e032574122f11737ae45d2ffcc59f8ec"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_aptitud_tierra/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3000484
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_aptitud_tierra/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 162236
      sha256: "dca0eaa78095b911da5b6bfce2cfc835ea1ac70d9f41cc557896c11da3e36dc5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aptitud_tierra/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aptitud_tierra/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aptitud_tierra/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.320485, -21.51837, -65.656302, -21.061699]
---

# Plan Director Cuenca Río Tupiza – Aptitud de Uso de la Tierra

PDCRT (Plan Director Cuenca Río Tupiza). Muestra la información relevante de Aptitud de Uso de la Tierra en la cuenca, en el marco del Plan Director de la Cuenca del Río Tupiza.

## Ficha técnica

- **Capa original:** `geonode:aptitud_tierra`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_aptitud_tierra`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_aptitud_tierra)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 12
- **Extensión WGS84:** `[-66.320485, -21.51837, -65.656302, -21.061699]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aptitud_tierra/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_aptitud_tierra) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_aptitud_tierra`).
[^metadata]: Metadatos de geonode:aptitud_tierra en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aptitud_tierra/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aptitud_tierra/datapackage.json`).
