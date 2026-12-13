---
type: "Dataset"
title: "Plan Director Cuenca Río Cotagaita – Lineas de Alta Tensión"
description: "PDCRCo (Plan Director de la Cuenca Río Cotagaita). Muestra la red y la información relevante de las lineas de alta tensión en el marco del Plan Director de la Cuenca del Río Cotagaita."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_lineas_at"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_lineas_at)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_lineas_at/metadata.json"
    title: "Metadatos de geonode:lineas_at en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_lineas_at/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Cotagaita – Lineas de Alta Tensión"
    alt_label:
      - "geonode:lineas_at"
      - "geodatosbolivia_mmaya_siarh_2_geonode_lineas_at"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_lineas_at/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4553
      sha256: "99bdaf526e2d10bea8748176a796794781c8c64eb6959309fc04baed2250d518"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_lineas_at/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3686
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_lineas_at/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21043
      sha256: "8b194973548ff730f817f2af840998910b4c2f4e27a85af17e5ddf7c670cb967"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_lineas_at/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_lineas_at/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_lineas_at/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.241577, -21.140724, -66.116699, -20.29666]
---

# Plan Director Cuenca Río Cotagaita – Lineas de Alta Tensión

PDCRCo (Plan Director de la Cuenca Río Cotagaita). Muestra la red y la información relevante de las lineas de alta tensión en el marco del Plan Director de la Cuenca del Río Cotagaita.

## Ficha técnica

- **Capa original:** `geonode:lineas_at`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_lineas_at`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_lineas_at)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-66.241577, -21.140724, -66.116699, -20.29666]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_lineas_at/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_lineas_at) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_lineas_at`).
[^metadata]: Metadatos de geonode:lineas_at en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_lineas_at/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_lineas_at/datapackage.json`).
