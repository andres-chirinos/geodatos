---
type: "Dataset"
title: "Plan Director Cuenca Río Cotagaita – Calidad Hídrica"
description: "PDCRCo (Plan Director de la Cuenca Río Cotagaita). Muestra la Puntos de muestreo de calidad de agua realizados en la gestión 2017 dentro del área intervención de la Cuenca Cotagaita."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_calidadhidrica_simonvh_2017"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_calidadhidrica_simonvh_2017)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_calidadhidrica_simonvh_2017/metadata.json"
    title: "Metadatos de geonode:calidadhidrica_simonvh_2017 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_calidadhidrica_simonvh_2017/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Cotagaita – Calidad Hídrica"
    alt_label:
      - "geonode:calidadhidrica_simonvh_2017"
      - "geodatosbolivia_mmaya_siarh_2_geonode_calidadhidrica_simonvh_2017"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_calidadhidrica_simonvh_2017/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3619
      sha256: "7d393bd8206a5b9323bc311c8f20157363000fae17d1eac04cf8f0cd1d9a6fc0"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_calidadhidrica_simonvh_2017/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5639
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_calidadhidrica_simonvh_2017/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21944
      sha256: "10bf0df1c68786af73d6624450700333514485492e861905405dd2af1493f294"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_calidadhidrica_simonvh_2017/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_calidadhidrica_simonvh_2017/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_calidadhidrica_simonvh_2017/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.215778, -20.871573, -65.434024, -20.371573]
---

# Plan Director Cuenca Río Cotagaita – Calidad Hídrica

PDCRCo (Plan Director de la Cuenca Río Cotagaita). Muestra la Puntos de muestreo de calidad de agua realizados  en la gestión 2017 dentro del área intervención de la Cuenca Cotagaita.

## Ficha técnica

- **Capa original:** `geonode:calidadhidrica_simonvh_2017`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_calidadhidrica_simonvh_2017`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_calidadhidrica_simonvh_2017)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 20
- **Extensión WGS84:** `[-66.215778, -20.871573, -65.434024, -20.371573]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_calidadhidrica_simonvh_2017/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_calidadhidrica_simonvh_2017) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_calidadhidrica_simonvh_2017`).
[^metadata]: Metadatos de geonode:calidadhidrica_simonvh_2017 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_calidadhidrica_simonvh_2017/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_calidadhidrica_simonvh_2017/datapackage.json`).
