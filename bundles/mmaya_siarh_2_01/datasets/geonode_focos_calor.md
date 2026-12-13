---
type: "Dataset"
title: "Plan Director Cuenca Rio Grande – Focos de Calor"
description: "PDCRG (Plan Director de la Cuenca Rio Grande). Muestra la georreferenciación y la información de focos de calor, en la Cuenca del Plan Director del Río Grande."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_focos_calor"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_focos_calor)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_focos_calor/metadata.json"
    title: "Metadatos de geonode:focos_calor en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_focos_calor/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Rio Grande – Focos de Calor"
    alt_label:
      - "geonode:focos_calor"
      - "geodatosbolivia_mmaya_siarh_2_geonode_focos_calor"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_focos_calor/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3740899
      sha256: "a726cdc2fed9bab67f8e4f717c0d2421527fc2545db75d1debf52823245a15ac"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_focos_calor/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 59410481
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_focos_calor/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2551753
      sha256: "4fee95b0e90859ab593669007dd68f4ba1c8907d5cc807db3dbf91bbefdf9b95"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_focos_calor/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_focos_calor/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_focos_calor/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.787, -20.095, -62.476667, -15.926667]
---

# Plan Director Cuenca Rio Grande – Focos de Calor

PDCRG (Plan Director de la Cuenca Rio Grande). Muestra la georreferenciación y la información de focos de calor, en la Cuenca del Plan Director del Río Grande.

## Ficha técnica

- **Capa original:** `geonode:focos_calor`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_focos_calor`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_focos_calor)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 121915
- **Extensión WGS84:** `[-66.787, -20.095, -62.476667, -15.926667]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_focos_calor/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_focos_calor) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_focos_calor`).
[^metadata]: Metadatos de geonode:focos_calor en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_focos_calor/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_focos_calor/datapackage.json`).
