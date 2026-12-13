---
type: "Dataset"
title: "Plan Director Cuenca Río Guadalquivir - Límite Cuenca"
description: "PDCRGu (Plan Director de la Cuenca Río Guadalquivir). Límites de la Unidad Hidrográfica del Plan Director de la Cuenca del Río Guadalquivir."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cuenca_rio_guadalquivir"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_cuenca_rio_guadalquivir)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuenca_rio_guadalquivir/metadata.json"
    title: "Metadatos de geonode:cuenca_rio_guadalquivir en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuenca_rio_guadalquivir/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Guadalquivir - Límite Cuenca"
    alt_label:
      - "geonode:cuenca_rio_guadalquivir"
      - "geodatosbolivia_mmaya_siarh_2_geonode_cuenca_rio_guadalquivir"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cuenca_rio_guadalquivir/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 117603
      sha256: "32a917617b29b92ef5035778343a198e29e6a5e6a8aff50e12dd54e35577146c"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cuenca_rio_guadalquivir/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 310462
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cuenca_rio_guadalquivir/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 42704
      sha256: "33414f3edf2647a79197e63f8fc7b239bc1c45e31dbbdce220261dd0afebc425"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuenca_rio_guadalquivir/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuenca_rio_guadalquivir/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuenca_rio_guadalquivir/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.051032, -22.062101, -64.402476, -21.213589]
---

# Plan Director Cuenca Río Guadalquivir - Límite Cuenca

PDCRGu (Plan Director de la Cuenca Río Guadalquivir). Límites de la Unidad Hidrográfica del Plan Director de la Cuenca del Río Guadalquivir.

## Ficha técnica

- **Capa original:** `geonode:cuenca_rio_guadalquivir`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_cuenca_rio_guadalquivir`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cuenca_rio_guadalquivir)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.051032, -22.062101, -64.402476, -21.213589]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuenca_rio_guadalquivir/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_cuenca_rio_guadalquivir) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cuenca_rio_guadalquivir`).
[^metadata]: Metadatos de geonode:cuenca_rio_guadalquivir en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuenca_rio_guadalquivir/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuenca_rio_guadalquivir/datapackage.json`).
