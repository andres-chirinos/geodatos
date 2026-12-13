---
type: "Dataset"
title: "Plan Director Cuenca Río Guadalquivir - Estaciones de Temperatura"
description: "PDCRGu (Plan Director de la Cuenca Río Guadalquivir). Muestra la georreferenciación e información relevante de las estaciones de temperatura ubicadas en el área del Plan Director de la Cuenca del Río Guadalquivir."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_estaciones_temperatura"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_estaciones_temperatura)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estaciones_temperatura/metadata.json"
    title: "Metadatos de geonode:estaciones_temperatura en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estaciones_temperatura/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Guadalquivir - Estaciones de Temperatura"
    alt_label:
      - "geonode:estaciones_temperatura"
      - "geodatosbolivia_mmaya_siarh_2_geonode_estaciones_temperatura"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_estaciones_temperatura/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4118
      sha256: "5683f60c0b72ed9d26d0b46249c8c3af048d009779292746229dae9d98d7e793"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_estaciones_temperatura/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4988
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_estaciones_temperatura/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21672
      sha256: "921bf5fc42577e681091f19c11dfd9eb24baf63d0dff4edc3044fc0d34ee44bf"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estaciones_temperatura/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estaciones_temperatura/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estaciones_temperatura/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.045, -22.024722, -64.550833, -21.268333]
---

# Plan Director Cuenca Río Guadalquivir - Estaciones de Temperatura

PDCRGu (Plan Director de la Cuenca Río Guadalquivir). Muestra la georreferenciación e información relevante de las estaciones de temperatura ubicadas en el área del Plan Director de la Cuenca del Río Guadalquivir.

## Ficha técnica

- **Capa original:** `geonode:estaciones_temperatura`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_estaciones_temperatura`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_estaciones_temperatura)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 14
- **Extensión WGS84:** `[-65.045, -22.024722, -64.550833, -21.268333]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estaciones_temperatura/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_estaciones_temperatura) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_estaciones_temperatura`).
[^metadata]: Metadatos de geonode:estaciones_temperatura en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estaciones_temperatura/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estaciones_temperatura/datapackage.json`).
