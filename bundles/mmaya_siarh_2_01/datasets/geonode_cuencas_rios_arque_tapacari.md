---
type: "Dataset"
title: "Plan Director Cuenca Río Arque y Tapacarí - Límite Cuenca"
description: "PDCRAyT (Plan Director de la Cuenca Rio Arque y Tapacarí). Muestra el límite de la cuenca de los Ríos Arque y Tapacarí."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cuencas_rios_arque_tapacari"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_cuencas_rios_arque_tapacari)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuencas_rios_arque_tapacari/metadata.json"
    title: "Metadatos de geonode:cuencas_rios_arque_tapacari en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuencas_rios_arque_tapacari/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Arque y Tapacarí - Límite Cuenca"
    alt_label:
      - "geonode:cuencas_rios_arque_tapacari"
      - "geodatosbolivia_mmaya_siarh_2_geonode_cuencas_rios_arque_tapacari"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cuencas_rios_arque_tapacari/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 145872
      sha256: "0f2e42d8abed6daec1f89e1fc14c2e7547fae7f676e903a070c1c8bd8d39784b"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cuencas_rios_arque_tapacari/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 412236
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cuencas_rios_arque_tapacari/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 59593
      sha256: "bc5ccd0c9a26496699e12c6a9bc6f8fd411373901127e31ed8dd16916af7c563"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuencas_rios_arque_tapacari/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuencas_rios_arque_tapacari/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuencas_rios_arque_tapacari/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.892401, -18.276694, -66.166966, -17.368706]
---

# Plan Director Cuenca Río Arque y Tapacarí - Límite Cuenca

PDCRAyT (Plan Director de la Cuenca Rio Arque y Tapacarí). Muestra el límite de la cuenca de los Ríos Arque y Tapacarí.

## Ficha técnica

- **Capa original:** `geonode:cuencas_rios_arque_tapacari`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_cuencas_rios_arque_tapacari`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cuencas_rios_arque_tapacari)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-66.892401, -18.276694, -66.166966, -17.368706]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuencas_rios_arque_tapacari/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_cuencas_rios_arque_tapacari) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cuencas_rios_arque_tapacari`).
[^metadata]: Metadatos de geonode:cuencas_rios_arque_tapacari en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuencas_rios_arque_tapacari/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuencas_rios_arque_tapacari/datapackage.json`).
