---
type: "Dataset"
title: "Plan Director Cuenca Río Pampa Huari – Riesgo de Sequia"
description: "PDCRPH (Plan Director de la Cuenca Rio Pampa Huari) Describe el riesgo de sequia en la cuenca del rio pampa Huari, elaborado en base a la ecuación de riesgos del Plan de Reducción de Riesgos y Desastres."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_r_sequia_disolv"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_r_sequia_disolv)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_r_sequia_disolv/metadata.json"
    title: "Metadatos de geonode:r_sequia_disolv en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_r_sequia_disolv/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pampa Huari – Riesgo de Sequia"
    alt_label:
      - "geonode:r_sequia_disolv"
      - "geodatosbolivia_mmaya_siarh_2_geonode_r_sequia_disolv"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_r_sequia_disolv/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1355934
      sha256: "d7326c47d1cef47d725dd461cbc6d569c7f6ff180ae25ce65cb02d6e98a8dfb0"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_r_sequia_disolv/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4489221
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_r_sequia_disolv/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 931587
      sha256: "184fed77e01848d1cab4c91cd28d2a7bf8c368287c26378d3a7af3afd8c66afa"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_r_sequia_disolv/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_r_sequia_disolv/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_r_sequia_disolv/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.187806, -19.73484, -65.639033, -19.294271]
---

# Plan Director Cuenca Río Pampa Huari – Riesgo de Sequia

PDCRPH (Plan Director de la Cuenca Rio Pampa Huari) Describe el riesgo de sequia en la cuenca del rio pampa Huari, elaborado en base a la ecuación de riesgos del Plan de Reducción de Riesgos y Desastres.

## Ficha técnica

- **Capa original:** `geonode:r_sequia_disolv`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_r_sequia_disolv`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_r_sequia_disolv)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-66.187806, -19.73484, -65.639033, -19.294271]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_r_sequia_disolv/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_r_sequia_disolv) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_r_sequia_disolv`).
[^metadata]: Metadatos de geonode:r_sequia_disolv en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_r_sequia_disolv/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_r_sequia_disolv/datapackage.json`).
