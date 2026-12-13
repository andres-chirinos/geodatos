---
type: "Dataset"
title: "Plan Director Cuenca Río Pampa Huari - ATEs Pertinencias"
description: "PDCRPH (Plan Director de la Cuenca Río Pampa Huari). Muestra la georreferenciación e información relevante de las AutorizacionesTransitorias Especiales pertenencias , en el marco del Plan Director de la Cuenca del Río Pampa Huari."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_ates_pertenencias"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_ates_pertenencias)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ates_pertenencias/metadata.json"
    title: "Metadatos de geonode:ates_pertenencias en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ates_pertenencias/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pampa Huari - ATEs Pertinencias"
    alt_label:
      - "geonode:ates_pertenencias"
      - "geodatosbolivia_mmaya_siarh_2_geonode_ates_pertenencias"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_ates_pertenencias/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 51326
      sha256: "1bddb36936037799a884f37e7c423b2279de3d6e71c3e8e2a413b2efbce3c398"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_ates_pertenencias/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 410707
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_ates_pertenencias/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 71369
      sha256: "d6189a9e5434c2a06c17e48199072da5d38400bac62ba860edb21516bf514e90"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ates_pertenencias/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ates_pertenencias/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ates_pertenencias/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.997892, -19.666039, -65.677824, -19.311183]
---

# Plan Director Cuenca Río Pampa Huari - ATEs Pertinencias

PDCRPH (Plan Director de la Cuenca Río Pampa Huari). Muestra la georreferenciación e información relevante de las AutorizacionesTransitorias Especiales pertenencias , en el marco del Plan Director de la Cuenca del Río Pampa Huari.

## Ficha técnica

- **Capa original:** `geonode:ates_pertenencias`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_ates_pertenencias`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_ates_pertenencias)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 428
- **Extensión WGS84:** `[-65.997892, -19.666039, -65.677824, -19.311183]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ates_pertenencias/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_ates_pertenencias) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_ates_pertenencias`).
[^metadata]: Metadatos de geonode:ates_pertenencias en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ates_pertenencias/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ates_pertenencias/datapackage.json`).
