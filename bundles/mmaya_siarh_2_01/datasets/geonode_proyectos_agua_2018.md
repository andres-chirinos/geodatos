---
type: "Dataset"
title: "Plan Director Cuenca Río Cotagaita – Proyectos Agua Potable 2018"
description: "PDCRCo (Plan Director de la Cuenca Río Cotagaita). Muestra la ubicación y la información relevante de proyectos de agua potable en la cuenca en el marco del Plan Director de la Cuenca del Río Cotagaita."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_proyectos_agua_2018"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_proyectos_agua_2018)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proyectos_agua_2018/metadata.json"
    title: "Metadatos de geonode:proyectos_agua_2018 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proyectos_agua_2018/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Cotagaita – Proyectos Agua Potable 2018"
    alt_label:
      - "geonode:proyectos_agua_2018"
      - "geodatosbolivia_mmaya_siarh_2_geonode_proyectos_agua_2018"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_proyectos_agua_2018/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3923
      sha256: "a124b5906c66defc9e3e41208ca6061b54b52a24cb8ef07a37df6a2315f47d71"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_proyectos_agua_2018/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 716
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_proyectos_agua_2018/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 16685
      sha256: "380d9b18f2eeaf2e7cffb314f9dd8b54c1338d0608dc83fcf20f3a3fa99f908b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proyectos_agua_2018/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proyectos_agua_2018/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proyectos_agua_2018/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.661358, -20.81391, -65.661358, -20.81391]
---

# Plan Director Cuenca Río Cotagaita – Proyectos Agua Potable 2018

PDCRCo (Plan Director de la Cuenca Río Cotagaita). Muestra la ubicación y la información relevante de proyectos de agua potable en la cuenca  en el marco del Plan Director de la Cuenca del Río Cotagaita.

## Ficha técnica

- **Capa original:** `geonode:proyectos_agua_2018`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_proyectos_agua_2018`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_proyectos_agua_2018)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.661358, -20.81391, -65.661358, -20.81391]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proyectos_agua_2018/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_proyectos_agua_2018) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_proyectos_agua_2018`).
[^metadata]: Metadatos de geonode:proyectos_agua_2018 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proyectos_agua_2018/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proyectos_agua_2018/datapackage.json`).
