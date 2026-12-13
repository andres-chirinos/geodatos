---
type: "Dataset"
title: "Plan Director Cuenca Río Grande - Áreas Protegidas Municipales"
description: "PDCRG (Plan Director de la Cuenca Rio Grande). Muestra la georreferenciación y la información de Áreas Protegidas a nivel Municipal en la Cuenca del Plan Director del Río Grande."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_aps_municipales"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_aps_municipales)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aps_municipales/metadata.json"
    title: "Metadatos de geonode:aps_municipales en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aps_municipales/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Grande - Áreas Protegidas Municipales"
    alt_label:
      - "geonode:aps_municipales"
      - "geodatosbolivia_mmaya_siarh_2_geonode_aps_municipales"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_aps_municipales/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 76010
      sha256: "9dc25b39db83287915c6ea91487c1a8721e099edad4d8d854fe95069447cecbc"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_aps_municipales/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 202704
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_aps_municipales/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 40837
      sha256: "6a147465815b0fd338199b851a6e0d2c860af7149e7082ccc2616cbb65323873"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aps_municipales/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aps_municipales/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aps_municipales/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.318288, -19.672342, -62.848327, -16.98974]
---

# Plan Director Cuenca Río Grande - Áreas Protegidas Municipales

PDCRG (Plan Director de la Cuenca Rio Grande). Muestra la georreferenciación y la información de Áreas Protegidas a nivel Municipal en la Cuenca del Plan Director del Río Grande.

## Ficha técnica

- **Capa original:** `geonode:aps_municipales`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_aps_municipales`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_aps_municipales)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 23
- **Extensión WGS84:** `[-66.318288, -19.672342, -62.848327, -16.98974]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aps_municipales/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_aps_municipales) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_aps_municipales`).
[^metadata]: Metadatos de geonode:aps_municipales en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aps_municipales/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aps_municipales/datapackage.json`).
