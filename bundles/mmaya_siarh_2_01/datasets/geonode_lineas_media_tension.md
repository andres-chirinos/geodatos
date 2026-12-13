---
type: "Dataset"
title: "Plan Director Cuenca Río Guadalquivir -Lineas de Media Tensión"
description: "PDCRGu (Plan Director de la Cuenca Río Guadalquivir). Muestra la georreferenciación e información de lineas de Transmisión de Media Tensión en el área del Plan Director de la Cuenca del Río Guadalquivir."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_lineas_media_tension"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_lineas_media_tension)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_lineas_media_tension/metadata.json"
    title: "Metadatos de geonode:lineas_media_tension en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_lineas_media_tension/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Guadalquivir -Lineas de Media Tensión"
    alt_label:
      - "geonode:lineas_media_tension"
      - "geodatosbolivia_mmaya_siarh_2_geonode_lineas_media_tension"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_lineas_media_tension/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 837577
      sha256: "7f79eb8edba7194bbe692bc4816c88deb2d5099eda9d7cad2db309787f924f4f"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_lineas_media_tension/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4899644
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_lineas_media_tension/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 339157
      sha256: "a0da4f4c242291cb1d881fb1c090dd15ec826223a5c2a6de0a5b2680f68f8c7d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_lineas_media_tension/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_lineas_media_tension/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_lineas_media_tension/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.996431, -22.029089, -64.421106, -21.217417]
---

# Plan Director Cuenca Río Guadalquivir -Lineas de Media Tensión

PDCRGu (Plan Director de la Cuenca Río Guadalquivir). Muestra la georreferenciación e información de lineas de Transmisión de Media  Tensión en el área del Plan Director de la Cuenca del Río Guadalquivir.

## Ficha técnica

- **Capa original:** `geonode:lineas_media_tension`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_lineas_media_tension`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_lineas_media_tension)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 8819
- **Extensión WGS84:** `[-64.996431, -22.029089, -64.421106, -21.217417]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_lineas_media_tension/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_lineas_media_tension) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_lineas_media_tension`).
[^metadata]: Metadatos de geonode:lineas_media_tension en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_lineas_media_tension/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_lineas_media_tension/datapackage.json`).
