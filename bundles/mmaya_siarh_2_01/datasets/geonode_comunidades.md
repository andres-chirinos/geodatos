---
type: "Dataset"
title: "Plan Director Cuenca Río Mizque - Comunidades"
description: "PDCRM (Plan Director de la Cuenca Río Mizque). Muestra la ubicacion y la información relevante de las comunidades, en el marco del Plan Director de la Cuenca Río Mizque."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_comunidades"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_comunidades)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_comunidades/metadata.json"
    title: "Metadatos de geonode:comunidades en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_comunidades/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Mizque - Comunidades"
    alt_label:
      - "geonode:comunidades"
      - "geodatosbolivia_mmaya_siarh_2_geonode_comunidades"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_comunidades/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 46593
      sha256: "8357537cb11371fa2cf53508a3a0aa00591b7c1568be50ace3837025c940bb6b"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_comunidades/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 182481
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_comunidades/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 44485
      sha256: "7c93c3da2c6fda173155c4ea4c40593083b1d1f1a23a2ab5670e05db4f3d1223"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_comunidades/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_comunidades/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_comunidades/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.758416, -18.722517, -64.126785, -17.504456]
---

# Plan Director Cuenca Río Mizque - Comunidades

PDCRM (Plan Director de la Cuenca Río Mizque). Muestra la ubicacion y la información relevante de las comunidades, en el marco del Plan Director de la Cuenca Río Mizque.

## Ficha técnica

- **Capa original:** `geonode:comunidades`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_comunidades`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_comunidades)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 766
- **Extensión WGS84:** `[-65.758416, -18.722517, -64.126785, -17.504456]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_comunidades/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_comunidades) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_comunidades`).
[^metadata]: Metadatos de geonode:comunidades en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_comunidades/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_comunidades/datapackage.json`).
