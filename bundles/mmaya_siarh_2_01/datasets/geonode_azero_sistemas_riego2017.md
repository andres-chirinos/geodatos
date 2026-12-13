---
type: "Dataset"
title: "Plan Director Cuenca Río Azero -Sistemas de Riego 2017"
description: "PDCRA (Plan Director de la Cuenca Río Azero). Muestra la ubicación e información relevante de los sistemas de riego 2017 en cuenca en el marco del Plan Director de la Cuenca del Río Azero."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_sistemas_riego2017"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_azero_sistemas_riego2017)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_sistemas_riego2017/metadata.json"
    title: "Metadatos de geonode:azero_sistemas_riego2017 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_sistemas_riego2017/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Azero -Sistemas de Riego 2017"
    alt_label:
      - "geonode:azero_sistemas_riego2017"
      - "geodatosbolivia_mmaya_siarh_2_geonode_azero_sistemas_riego2017"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_sistemas_riego2017/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 15248
      sha256: "44655bb40d7a4a5f126d80b4017328ae875af6323cf1b9eb54354fce6c75635b"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_sistemas_riego2017/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 66905
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_sistemas_riego2017/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 35480
      sha256: "10d06434708270020e19c7e1ddc11fbd487a49818cb5d9cfbe75eb9164c80473"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_sistemas_riego2017/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_sistemas_riego2017/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_sistemas_riego2017/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.605, -20.067778, -63.984722, -19.016667]
---

# Plan Director Cuenca Río Azero -Sistemas de Riego 2017

PDCRA (Plan Director de la Cuenca  Río Azero). Muestra la ubicación e información relevante de los sistemas de riego 2017 en cuenca en el marco del Plan Director de la Cuenca del  Río Azero.

## Ficha técnica

- **Capa original:** `geonode:azero_sistemas_riego2017`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_azero_sistemas_riego2017`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_sistemas_riego2017)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 99
- **Extensión WGS84:** `[-64.605, -20.067778, -63.984722, -19.016667]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_sistemas_riego2017/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_azero_sistemas_riego2017) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_sistemas_riego2017`).
[^metadata]: Metadatos de geonode:azero_sistemas_riego2017 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_sistemas_riego2017/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_sistemas_riego2017/datapackage.json`).
