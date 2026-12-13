---
type: "Dataset"
title: "Plan Director Cuenca Río Pampa Huari – Riesgo de Inundación"
description: "PDCRPH (Plan Director de la Cuenca Rio Pampa Huari) Describe el riesgo de inundación en la cuenca del rio pampa Huari, elaborado en base a la ecuación de riesgos del Plan de Reducción de Riesgos y Desastres Identificados según clasificación: muy bajo, bajo, moderado, alto, muy alto."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_r_inundacion_oficial_disolv"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_r_inundacion_oficial_disolv)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_r_inundacion_oficial_disolv/metadata.json"
    title: "Metadatos de geonode:r_inundacion_oficial_disolv en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_r_inundacion_oficial_disolv/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pampa Huari – Riesgo de Inundación"
    alt_label:
      - "geonode:r_inundacion_oficial_disolv"
      - "geodatosbolivia_mmaya_siarh_2_geonode_r_inundacion_oficial_disolv"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_r_inundacion_oficial_disolv/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 655354
      sha256: "edfac82dcd273c064c7c32fded88af343a89076b0800a409f73c3e3538b4df95"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_r_inundacion_oficial_disolv/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2239977
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_r_inundacion_oficial_disolv/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 499096
      sha256: "00e9c3af4f0bb36b8d1ad122fa383bca6a900c9cf8e951ba7415d4591a585e31"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_r_inundacion_oficial_disolv/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_r_inundacion_oficial_disolv/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_r_inundacion_oficial_disolv/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.187806, -19.73484, -65.639033, -19.294271]
---

# Plan Director Cuenca Río Pampa Huari – Riesgo de Inundación

PDCRPH (Plan Director de la Cuenca Rio Pampa Huari) Describe el riesgo de inundación en la cuenca del rio pampa Huari, elaborado en base a la ecuación de riesgos del Plan de Reducción de Riesgos y Desastres 
Identificados según clasificación: muy bajo, bajo, moderado, alto, muy alto.

## Ficha técnica

- **Capa original:** `geonode:r_inundacion_oficial_disolv`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_r_inundacion_oficial_disolv`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_r_inundacion_oficial_disolv)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-66.187806, -19.73484, -65.639033, -19.294271]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_r_inundacion_oficial_disolv/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_r_inundacion_oficial_disolv) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_r_inundacion_oficial_disolv`).
[^metadata]: Metadatos de geonode:r_inundacion_oficial_disolv en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_r_inundacion_oficial_disolv/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_r_inundacion_oficial_disolv/datapackage.json`).
