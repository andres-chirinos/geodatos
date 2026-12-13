---
type: "Dataset"
title: "Plan Director Cuenca Río Yapacaní - Parque Nacional Amboro"
description: "PDCRY (Plan Director de la Cuenca Río Yapacaní). Muestra la ubicación y la información relevante del parque nacional Amboro, en el marco del Plan Director de la Cuenca del Río Yapacaní."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_parque_amboro"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_parque_amboro)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_parque_amboro/metadata.json"
    title: "Metadatos de geonode:parque_amboro en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_parque_amboro/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Yapacaní - Parque Nacional Amboro"
    alt_label:
      - "geonode:parque_amboro"
      - "geodatosbolivia_mmaya_siarh_2_geonode_parque_amboro"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_parque_amboro/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 54327
      sha256: "986acdab945ecad3f83907bf54f28838f2edb5ffc79fc4b82c743d34c1f7b179"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_parque_amboro/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 130951
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_parque_amboro/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 33421
      sha256: "4ce85e63be898e3bc0efe95bf384864baa78c1dcc1bb3a9f629e76a494dac3dd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_parque_amboro/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_parque_amboro/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_parque_amboro/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.365231, -18.103169, -63.481868, -17.410862]
---

# Plan Director Cuenca Río Yapacaní - Parque Nacional Amboro

PDCRY (Plan Director de la Cuenca Río Yapacaní). Muestra la ubicación y la información relevante del parque nacional Amboro, en el marco del Plan Director de la Cuenca del Río Yapacaní.

## Ficha técnica

- **Capa original:** `geonode:parque_amboro`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_parque_amboro`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_parque_amboro)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-64.365231, -18.103169, -63.481868, -17.410862]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_parque_amboro/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_parque_amboro) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_parque_amboro`).
[^metadata]: Metadatos de geonode:parque_amboro en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_parque_amboro/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_parque_amboro/datapackage.json`).
