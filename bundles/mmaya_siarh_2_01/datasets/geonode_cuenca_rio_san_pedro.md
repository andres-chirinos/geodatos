---
type: "Dataset"
title: "Plan Director Cuenca Río San Pedro - Límite Cuenca"
description: "PDCRSP (Plan Director de la Cuenca Río San Pedro). Muestra los límites de la Cuenca Rio San Pedro en el marco del Plan Director."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cuenca_rio_san_pedro"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_cuenca_rio_san_pedro)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuenca_rio_san_pedro/metadata.json"
    title: "Metadatos de geonode:cuenca_rio_san_pedro en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuenca_rio_san_pedro/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río San Pedro - Límite Cuenca"
    alt_label:
      - "geonode:cuenca_rio_san_pedro"
      - "geodatosbolivia_mmaya_siarh_2_geonode_cuenca_rio_san_pedro"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cuenca_rio_san_pedro/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 323352
      sha256: "51bd31c0481c37b800127e17022f3dcaac63dfaa30b70f55f63cf02b180caa64"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cuenca_rio_san_pedro/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 629193
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cuenca_rio_san_pedro/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 49601
      sha256: "4eb8c227370f7fbdd989c73aa42961eafc97d7b6a9709011f92c3fbb09455c01"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuenca_rio_san_pedro/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuenca_rio_san_pedro/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuenca_rio_san_pedro/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.839073, -19.09554, -65.341841, -17.896681]
---

# Plan Director Cuenca Río San Pedro - Límite Cuenca

PDCRSP (Plan Director de la Cuenca Río San Pedro). Muestra los límites de la Cuenca Rio San Pedro en el marco del Plan Director.

## Ficha técnica

- **Capa original:** `geonode:cuenca_rio_san_pedro`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_cuenca_rio_san_pedro`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cuenca_rio_san_pedro)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-66.839073, -19.09554, -65.341841, -17.896681]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuenca_rio_san_pedro/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_cuenca_rio_san_pedro) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cuenca_rio_san_pedro`).
[^metadata]: Metadatos de geonode:cuenca_rio_san_pedro en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuenca_rio_san_pedro/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuenca_rio_san_pedro/datapackage.json`).
