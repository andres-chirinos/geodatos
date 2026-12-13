---
type: "Dataset"
title: "14 Cuencas Estratégicas"
description: "Muestra las cuencas estratégicas establecidas por el VRHR"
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_14_ce"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_14_ce)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_14_ce/metadata.json"
    title: "Metadatos de geonode:_14_ce en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_14_ce/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "14 Cuencas Estratégicas"
    alt_label:
      - "geonode:_14_ce"
      - "geodatosbolivia_mmaya_siarh_2_geonode_14_ce"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_14_ce/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3342239
      sha256: "aee14e04e53e6cc2dd5c1cd3e81516b2fe48156562d3fa0f25c4fe5103ecaf59"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_14_ce/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8902623
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_14_ce/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 374441
      sha256: "b31a5c469e0aa8106abfde8b8c22084c673c30fce48ad97dd0f17878d7dee648"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_14_ce/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_14_ce/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_14_ce/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.231555, -22.062101, -62.472788, -15.924169]
---

# 14 Cuencas Estratégicas

Muestra las cuencas estratégicas establecidas por el VRHR

## Ficha técnica

- **Capa original:** `geonode:_14_ce`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_14_ce`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_14_ce)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 15
- **Extensión WGS84:** `[-69.231555, -22.062101, -62.472788, -15.924169]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_14_ce/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_14_ce) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_14_ce`).
[^metadata]: Metadatos de geonode:_14_ce en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_14_ce/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_14_ce/datapackage.json`).
