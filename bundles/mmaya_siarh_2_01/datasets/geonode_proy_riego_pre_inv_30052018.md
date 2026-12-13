---
type: "Dataset"
title: "Proyectos Riego (pre-inversión)"
description: "Proyectos de riego de pre-inversión al 01/12/2019"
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_proy_riego_pre_inv_30052018"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_proy_riego_pre_inv_30052018)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proy_riego_pre_inv_30052018/metadata.json"
    title: "Metadatos de geonode:proy_riego_pre_inv_30052018_ en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proy_riego_pre_inv_30052018/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Proyectos Riego (pre-inversión)"
    alt_label:
      - "geonode:proy_riego_pre_inv_30052018_"
      - "geodatosbolivia_mmaya_siarh_2_geonode_proy_riego_pre_inv_30052018"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_proy_riego_pre_inv_30052018/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 59084
      sha256: "4ec533f7c2c07e1a30c0b02869d518022921e8eefcf1a1518014ad003c49443b"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_proy_riego_pre_inv_30052018/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 325325
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_proy_riego_pre_inv_30052018/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 48693
      sha256: "58d093f09d013c96bd082fad6abcb840ef93ab796acd080078cec9d13a458d32"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proy_riego_pre_inv_30052018/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proy_riego_pre_inv_30052018/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proy_riego_pre_inv_30052018/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.251078, -22.772218, -59.755981, -13.757061]
---

# Proyectos Riego (pre-inversión)

Proyectos de riego de pre-inversión al 01/12/2019

## Ficha técnica

- **Capa original:** `geonode:proy_riego_pre_inv_30052018_`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_proy_riego_pre_inv_30052018`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_proy_riego_pre_inv_30052018)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 447
- **Extensión WGS84:** `[-69.251078, -22.772218, -59.755981, -13.757061]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proy_riego_pre_inv_30052018/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_proy_riego_pre_inv_30052018) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_proy_riego_pre_inv_30052018`).
[^metadata]: Metadatos de geonode:proy_riego_pre_inv_30052018_ en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proy_riego_pre_inv_30052018/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proy_riego_pre_inv_30052018/datapackage.json`).
