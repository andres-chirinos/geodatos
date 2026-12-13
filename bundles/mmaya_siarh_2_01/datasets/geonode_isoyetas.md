---
type: "Dataset"
title: "Plan Director Cuenca Río Mizque - Isoyetas"
description: "PDCRM (Plan Director de la Cuenca Río Mizque). Muestra las lineas isoyetas y la información relevante, en el marco del Plan Director de la Cuenca Río Mizque."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_isoyetas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_isoyetas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_isoyetas/metadata.json"
    title: "Metadatos de geonode:isoyetas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_isoyetas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Mizque - Isoyetas"
    alt_label:
      - "geonode:isoyetas"
      - "geodatosbolivia_mmaya_siarh_2_geonode_isoyetas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_isoyetas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 356344
      sha256: "b0b8c2ce65fad614ddf3bd11ac46fd913c758792fb224cdd9c2ae6ad803ce972"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_isoyetas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 661552
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_isoyetas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 58609
      sha256: "a089a893ed76d177e9dd3d436a7541c3d8ea9bf3c2984d8b1eaefb47ce33e2fd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_isoyetas/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_isoyetas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_isoyetas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.791863, -18.734165, -64.111134, -17.490287]
---

# Plan Director Cuenca Río Mizque - Isoyetas

PDCRM (Plan Director de la Cuenca Río Mizque).  Muestra las lineas isoyetas y la  información relevante, en el marco del Plan Director de la Cuenca Río  Mizque.

## Ficha técnica

- **Capa original:** `geonode:isoyetas`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_isoyetas`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_isoyetas)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-65.791863, -18.734165, -64.111134, -17.490287]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_isoyetas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_isoyetas) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_isoyetas`).
[^metadata]: Metadatos de geonode:isoyetas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_isoyetas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_isoyetas/datapackage.json`).
