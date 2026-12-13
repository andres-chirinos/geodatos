---
type: "Dataset"
title: "Plan Director Cuenca Río Mizque - Cambio Climatico"
description: "PDCRM (Plan Director de la Cuenca Río Mizque). Muestra la información relevante del cambio climatico, en el marco del Plan Director de la Cuenca Río Mizque."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cambio_climatico"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_cambio_climatico)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cambio_climatico/metadata.json"
    title: "Metadatos de geonode:cambio_climatico en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cambio_climatico/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Mizque - Cambio Climatico"
    alt_label:
      - "geonode:cambio_climatico"
      - "geodatosbolivia_mmaya_siarh_2_geonode_cambio_climatico"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cambio_climatico/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 570544
      sha256: "1d35e4f61b5d23ddd85bdb2d285d9ea1c40cec31e43b03e0fdbf382ec53a6e86"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cambio_climatico/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1343925
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cambio_climatico/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 194775
      sha256: "1382c07b0d7cbb58522efd661b07aa42caa84e40c37c56e7b61a446f56b7d7c8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cambio_climatico/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cambio_climatico/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cambio_climatico/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.791863, -18.734165, -64.111134, -17.490287]
---

# Plan Director Cuenca Río Mizque - Cambio Climatico

PDCRM (Plan Director de la Cuenca Río Mizque).  Muestra la información relevante del cambio climatico, en el marco del Plan Director de la Cuenca Río  Mizque.

## Ficha técnica

- **Capa original:** `geonode:cambio_climatico`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_cambio_climatico`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cambio_climatico)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 216
- **Extensión WGS84:** `[-65.791863, -18.734165, -64.111134, -17.490287]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cambio_climatico/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_cambio_climatico) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cambio_climatico`).
[^metadata]: Metadatos de geonode:cambio_climatico en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cambio_climatico/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cambio_climatico/datapackage.json`).
