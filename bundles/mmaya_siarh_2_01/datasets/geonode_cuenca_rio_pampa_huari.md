---
type: "Dataset"
title: "Plan Director Cuenca Río Pampa Huari - Límite Cuenca"
description: "PDCRPH (Plan Director de la Cuenca Río Pampa Huari). Muestra los límites de la Cuenca Pampa Huari en el marco del Plan Director."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cuenca_rio_pampa_huari"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_cuenca_rio_pampa_huari)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuenca_rio_pampa_huari/metadata.json"
    title: "Metadatos de geonode:cuenca_rio_pampa_huari en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuenca_rio_pampa_huari/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pampa Huari - Límite Cuenca"
    alt_label:
      - "geonode:cuenca_rio_pampa_huari"
      - "geodatosbolivia_mmaya_siarh_2_geonode_cuenca_rio_pampa_huari"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cuenca_rio_pampa_huari/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 53103
      sha256: "d309d9161c6b990e566120ce9fd194770944b404f1f4918b0484097f35b700a6"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cuenca_rio_pampa_huari/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 135078
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cuenca_rio_pampa_huari/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 44381
      sha256: "5d03afd02b6af7d0f144499d92fa5c7f703227555d10cf9b3342942091f42f16"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuenca_rio_pampa_huari/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuenca_rio_pampa_huari/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuenca_rio_pampa_huari/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.187806, -19.73484, -65.639033, -19.294271]
---

# Plan Director Cuenca Río Pampa Huari - Límite Cuenca

PDCRPH (Plan Director de la Cuenca Río Pampa Huari). Muestra los límites de la Cuenca Pampa Huari en el marco del Plan Director.

## Ficha técnica

- **Capa original:** `geonode:cuenca_rio_pampa_huari`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_cuenca_rio_pampa_huari`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cuenca_rio_pampa_huari)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-66.187806, -19.73484, -65.639033, -19.294271]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuenca_rio_pampa_huari/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_cuenca_rio_pampa_huari) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cuenca_rio_pampa_huari`).
[^metadata]: Metadatos de geonode:cuenca_rio_pampa_huari en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuenca_rio_pampa_huari/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuenca_rio_pampa_huari/datapackage.json`).
