---
type: "Dataset"
title: "Plan Director Cuenca Río Rocha - Vegetación"
description: "PDCRR (Plan Director de la Cuenca Río Rocha). Muestra la informacion relevante de la cobertura vegetal, en el marco del Plan Director Cuenca Rio Rocha."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_vegetacion_conam"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_vegetacion_conam)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_vegetacion_conam/metadata.json"
    title: "Metadatos de geonode:vegetacion_conam en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_vegetacion_conam/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Rocha - Vegetación"
    alt_label:
      - "geonode:vegetacion_conam"
      - "geodatosbolivia_mmaya_siarh_2_geonode_vegetacion_conam"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_vegetacion_conam/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5021760
      sha256: "1b42b2d7b584c5eb767b0d9878737dec97417dc874ba2c8a9a70f44616057775"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_vegetacion_conam/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 16554013
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_vegetacion_conam/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1938623
      sha256: "ed73574da541280353955de9182abc1d35488461c45b0275216b4126f7dafcb3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_vegetacion_conam/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_vegetacion_conam/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_vegetacion_conam/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.537155, -17.870174, -65.58128, -17.231799]
---

# Plan Director Cuenca Río Rocha - Vegetación

PDCRR (Plan Director de la Cuenca Río Rocha). Muestra la informacion relevante de la cobertura vegetal, en el marco del Plan Director Cuenca Rio Rocha.

## Ficha técnica

- **Capa original:** `geonode:vegetacion_conam`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_vegetacion_conam`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_vegetacion_conam)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1709
- **Extensión WGS84:** `[-66.537155, -17.870174, -65.58128, -17.231799]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_vegetacion_conam/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_vegetacion_conam) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_vegetacion_conam`).
[^metadata]: Metadatos de geonode:vegetacion_conam en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_vegetacion_conam/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_vegetacion_conam/datapackage.json`).
