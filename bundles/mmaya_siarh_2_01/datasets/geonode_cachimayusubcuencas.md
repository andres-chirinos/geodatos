---
type: "Dataset"
title: "Plan Director Cuenca Río Cachimayu - Subcuencas"
description: "PDCRCa (Plan Director de la Cuenca Rio Cachimayu). Muestra las subcuencas delimitados y codificados por el metodo Pfafstetterlos, en el marco del Plan Director de la del Río Cachimayu."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cachimayusubcuencas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_cachimayusubcuencas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cachimayusubcuencas/metadata.json"
    title: "Metadatos de geonode:cachimayusubcuencas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cachimayusubcuencas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Cachimayu - Subcuencas"
    alt_label:
      - "geonode:cachimayusubcuencas"
      - "geodatosbolivia_mmaya_siarh_2_geonode_cachimayusubcuencas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cachimayusubcuencas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 243171
      sha256: "a0a26bbb1d2f64686aa96926a542b6e58287ec08a0aca8bfa8640afa7575169c"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cachimayusubcuencas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 601799
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cachimayusubcuencas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 68310
      sha256: "c9e1adf2db1abe4769d9aad3d3db2cfb6c7ff0039fac2fa264eef35a5e3fe816"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cachimayusubcuencas/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cachimayusubcuencas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cachimayusubcuencas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.861014, -19.313332, -65.16711, -18.701649]
---

# Plan Director Cuenca Río Cachimayu - Subcuencas

PDCRCa (Plan Director de la Cuenca Rio Cachimayu). Muestra las subcuencas delimitados y codificados por el metodo Pfafstetterlos, en el marco del Plan Director de la del Río Cachimayu.

## Ficha técnica

- **Capa original:** `geonode:cachimayusubcuencas`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_cachimayusubcuencas`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cachimayusubcuencas)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-65.861014, -19.313332, -65.16711, -18.701649]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cachimayusubcuencas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_cachimayusubcuencas) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cachimayusubcuencas`).
[^metadata]: Metadatos de geonode:cachimayusubcuencas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cachimayusubcuencas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cachimayusubcuencas/datapackage.json`).
