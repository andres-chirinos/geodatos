---
type: "Dataset"
title: "Plan Director Cuenca Río Cotagaita – Proyectos de Riego (Inversión)"
description: "PDCRCo (Plan Director de la Cuenca Río Cotagaita). Muestra la ubicación y la información relevante de Proyectos de Riego inversión (05/03/2018) en el marco del Plan Director de la Cuenca del Río Cotagaita."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_mmaya_riego_inv_05_03_2018"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_mmaya_riego_inv_05_03_2018)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mmaya_riego_inv_05_03_2018/metadata.json"
    title: "Metadatos de geonode:mmaya_riego_inv_05_03_2018 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mmaya_riego_inv_05_03_2018/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Cotagaita – Proyectos de Riego (Inversión)"
    alt_label:
      - "geonode:mmaya_riego_inv_05_03_2018"
      - "geodatosbolivia_mmaya_siarh_2_geonode_mmaya_riego_inv_05_03_2018"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_mmaya_riego_inv_05_03_2018/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6899
      sha256: "d6f0017d37b222f204b68ce9a457089404e497122e320028108c36d2b81862ed"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_mmaya_riego_inv_05_03_2018/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6130
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_mmaya_riego_inv_05_03_2018/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22322
      sha256: "545d4d3dfbd23824b3cbf93e4a424ddb37517daa853ba9fbd32ea3310efbcccd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mmaya_riego_inv_05_03_2018/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mmaya_riego_inv_05_03_2018/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mmaya_riego_inv_05_03_2018/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.138723, -20.98493, -65.570271, -20.772482]
---

# Plan Director Cuenca Río Cotagaita – Proyectos de Riego (Inversión)

PDCRCo (Plan Director de la Cuenca Río Cotagaita). Muestra la ubicación y la información relevante de Proyectos de Riego inversión (05/03/2018) en el marco del Plan Director de la Cuenca del Río Cotagaita.

## Ficha técnica

- **Capa original:** `geonode:mmaya_riego_inv_05_03_2018`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_mmaya_riego_inv_05_03_2018`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_mmaya_riego_inv_05_03_2018)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-66.138723, -20.98493, -65.570271, -20.772482]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mmaya_riego_inv_05_03_2018/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_mmaya_riego_inv_05_03_2018) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_mmaya_riego_inv_05_03_2018`).
[^metadata]: Metadatos de geonode:mmaya_riego_inv_05_03_2018 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mmaya_riego_inv_05_03_2018/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mmaya_riego_inv_05_03_2018/datapackage.json`).
