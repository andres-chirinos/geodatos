---
type: "Dataset"
title: "16 Municipios Chiquitania"
description: "16 Municipios Chiquitania"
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_municipios_chiquitania"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_municipios_chiquitania)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_municipios_chiquitania/metadata.json"
    title: "Metadatos de geonode:municipios_chiquitania en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_municipios_chiquitania/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "16 Municipios Chiquitania"
    alt_label:
      - "geonode:municipios_chiquitania"
      - "geodatosbolivia_mmaya_siarh_2_geonode_municipios_chiquitania"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_municipios_chiquitania/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 839738
      sha256: "2bbf7dd9cb9590a3218724b0d8610db3a92ba1691f6e18f46a2d7a2a94bb2d2d"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_municipios_chiquitania/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2375171
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_municipios_chiquitania/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 145308
      sha256: "5f4ed8c8fb78ccdaaed058dcb373e692a418032b46b1b0dc891899b441e56354"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_municipios_chiquitania/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_municipios_chiquitania/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_municipios_chiquitania/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.729661, -20.442616, -57.636517, -13.475739]
---

# 16 Municipios Chiquitania

16 Municipios Chiquitania

## Ficha técnica

- **Capa original:** `geonode:municipios_chiquitania`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_municipios_chiquitania`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_municipios_chiquitania)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 16
- **Extensión WGS84:** `[-64.729661, -20.442616, -57.636517, -13.475739]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_municipios_chiquitania/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_municipios_chiquitania) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_municipios_chiquitania`).
[^metadata]: Metadatos de geonode:municipios_chiquitania en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_municipios_chiquitania/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_municipios_chiquitania/datapackage.json`).
