---
type: "Dataset"
title: "Plan Director Cuenca Río Guadalquivir - Plan Uso del Suelo"
description: "PDCRGu (Plan Director de la Cuenca Río Guadalquivir). Muestra la cobertura del Plan de Uso del Suelo de la Cuenca del Rio Guadalquivir."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_plan_uso_suelo_2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_plan_uso_suelo_2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_plan_uso_suelo_2/metadata.json"
    title: "Metadatos de geonode:plan_uso_suelo_2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_plan_uso_suelo_2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Guadalquivir - Plan Uso del Suelo"
    alt_label:
      - "geonode:plan_uso_suelo_2"
      - "geodatosbolivia_mmaya_siarh_2_geonode_plan_uso_suelo_2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_plan_uso_suelo_2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 315521
      sha256: "46f18c80b37abb0c371e90f8f9b87a680b4344f6a9845f10661cf27ca36db7d4"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_plan_uso_suelo_2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 811125
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_plan_uso_suelo_2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 179843
      sha256: "7ba0d02e59f236c291e27e9c0d9f9d7f5d2e3a820e72215aa3af391d06b0133a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_plan_uso_suelo_2/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_plan_uso_suelo_2/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_plan_uso_suelo_2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.051032, -22.062101, -64.402476, -21.213589]
---

# Plan Director Cuenca Río Guadalquivir - Plan Uso del Suelo

PDCRGu (Plan Director de la Cuenca Río Guadalquivir). Muestra la  cobertura del Plan de Uso del Suelo de la Cuenca del Rio Guadalquivir.

## Ficha técnica

- **Capa original:** `geonode:plan_uso_suelo_2`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_plan_uso_suelo_2`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_plan_uso_suelo_2)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 98
- **Extensión WGS84:** `[-65.051032, -22.062101, -64.402476, -21.213589]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_plan_uso_suelo_2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_plan_uso_suelo_2) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_plan_uso_suelo_2`).
[^metadata]: Metadatos de geonode:plan_uso_suelo_2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_plan_uso_suelo_2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_plan_uso_suelo_2/datapackage.json`).
