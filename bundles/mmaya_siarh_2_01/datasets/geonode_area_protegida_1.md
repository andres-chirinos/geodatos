---
type: "Dataset"
title: "Areas Protegidas Chiquitania"
description: "Areas Protegidas Chiquitania"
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_area_protegida_1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_area_protegida_1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_area_protegida_1/metadata.json"
    title: "Metadatos de geonode:area_protegida_1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_area_protegida_1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Areas Protegidas Chiquitania"
    alt_label:
      - "geonode:area_protegida_1"
      - "geodatosbolivia_mmaya_siarh_2_geonode_area_protegida_1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_area_protegida_1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 23934
      sha256: "dab19263f05aab7c4c9fee094a8def4abb6abcf23249eea0760161495b1cccbd"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_area_protegida_1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 51060
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_area_protegida_1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 36344
      sha256: "3e937a87db5c73647ef8d02887f96f04ddf6ebbe8e44892b3605d4f96e2b8265"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_area_protegida_1/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_area_protegida_1/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_area_protegida_1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-62.430376, -20.250584, -57.454202, -16.623921]
---

# Areas Protegidas Chiquitania

Areas Protegidas Chiquitania

## Ficha técnica

- **Capa original:** `geonode:area_protegida_1`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_area_protegida_1`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_area_protegida_1)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-62.430376, -20.250584, -57.454202, -16.623921]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_area_protegida_1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_area_protegida_1) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_area_protegida_1`).
[^metadata]: Metadatos de geonode:area_protegida_1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_area_protegida_1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_area_protegida_1/datapackage.json`).
