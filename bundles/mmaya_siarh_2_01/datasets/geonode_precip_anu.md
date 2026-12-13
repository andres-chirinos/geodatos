---
type: "Dataset"
title: "Plan Director Cuenca Río Pampa Huari – Precipitación Anual"
description: "PDCRPH (Plan Director de la Cuenca Rio Pampa Huari) Describe la precipitación total disponible en la cuenca del rio pampa Huari, elaborado en base a datos disponibles de estaciones meteorológicas disponibles hasta el año 2017 fuente SENAMHI Valores: 464 mm 410 mm 450 mm 400 mm 440 mm 390 mm 430 mm…"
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_precip_anu"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_precip_anu)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_precip_anu/metadata.json"
    title: "Metadatos de geonode:precip_anu en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_precip_anu/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pampa Huari – Precipitación Anual"
    alt_label:
      - "geonode:precip_anu"
      - "geodatosbolivia_mmaya_siarh_2_geonode_precip_anu"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_precip_anu/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 18276
      sha256: "77b24ffc3aa2e45fcb9c25e35af50d878438d231dfbec23223b9ab94b4c77b1d"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_precip_anu/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 58977
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_precip_anu/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 49179
      sha256: "8698bdc80c77616774267cf051df5cb2670d6f662dc3906136c5ecdc7fafd872"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_precip_anu/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_precip_anu/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_precip_anu/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.187859, -19.734668, -65.638991, -19.294209]
---

# Plan Director Cuenca Río Pampa Huari – Precipitación Anual

PDCRPH (Plan Director de la Cuenca Rio Pampa Huari) Describe la precipitación total disponible en la cuenca del rio pampa Huari, elaborado en base a datos disponibles de estaciones meteorológicas disponibles hasta el año 2017 fuente SENAMHI
Valores: 
                         464 mm       410 mm
                         450 mm       400 mm
                         440 mm       390 mm
                         430 mm       380 mm
                         420 mm       370 mm

## Ficha técnica

- **Capa original:** `geonode:precip_anu`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_precip_anu`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_precip_anu)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 24
- **Extensión WGS84:** `[-66.187859, -19.734668, -65.638991, -19.294209]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_precip_anu/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_precip_anu) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_precip_anu`).
[^metadata]: Metadatos de geonode:precip_anu en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_precip_anu/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_precip_anu/datapackage.json`).
