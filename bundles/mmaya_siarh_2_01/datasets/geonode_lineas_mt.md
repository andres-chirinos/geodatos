---
type: "Dataset"
title: "Plan Director Cuenca Río Cotagaita – Lineas de Media Tensión"
description: "PDCRCo (Plan Director de la Cuenca Río Cotagaita). Muestra la red y la información relevante de las lineas de media tensión en el marco del Plan Director de la Cuenca del Río Cotagaita."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_lineas_mt"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_lineas_mt)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_lineas_mt/metadata.json"
    title: "Metadatos de geonode:lineas_mt en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_lineas_mt/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Cotagaita – Lineas de Media Tensión"
    alt_label:
      - "geonode:lineas_mt"
      - "geodatosbolivia_mmaya_siarh_2_geonode_lineas_mt"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_lineas_mt/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 23330
      sha256: "aaabe4b1e931f49590f047120d7dcc2924dc22ec13bc708f21bc0b015073bef8"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_lineas_mt/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 97798
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_lineas_mt/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 49556
      sha256: "7ba01d78ed3e7dec6aed5c88440e18e4dfaebbe687fdea8647221da1c15b016e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_lineas_mt/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_lineas_mt/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_lineas_mt/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.311347, -21.334855, -65.541547, -20.596024]
---

# Plan Director Cuenca Río Cotagaita – Lineas de Media Tensión

PDCRCo (Plan Director de la Cuenca Río Cotagaita). Muestra la red y la información relevante de las lineas de media tensión en el marco del Plan Director de la Cuenca del Río Cotagaita.

## Ficha técnica

- **Capa original:** `geonode:lineas_mt`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_lineas_mt`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_lineas_mt)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 326
- **Extensión WGS84:** `[-66.311347, -21.334855, -65.541547, -20.596024]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_lineas_mt/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_lineas_mt) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_lineas_mt`).
[^metadata]: Metadatos de geonode:lineas_mt en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_lineas_mt/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_lineas_mt/datapackage.json`).
