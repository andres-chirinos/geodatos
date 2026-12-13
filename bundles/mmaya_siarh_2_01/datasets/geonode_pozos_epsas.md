---
type: "Dataset"
title: "Pozos EPSAS"
description: "Pozos EPSAS Municipios Chiquitania"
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pozos_epsas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_pozos_epsas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pozos_epsas/metadata.json"
    title: "Metadatos de geonode:pozos_epsas_ en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pozos_epsas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Pozos EPSAS"
    alt_label:
      - "geonode:pozos_epsas_"
      - "geodatosbolivia_mmaya_siarh_2_geonode_pozos_epsas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pozos_epsas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4276
      sha256: "10fd72a3c17bc90f4af7f69e0d0fa64df9fea7c2deddc8fbc3c9dd95f5ef16fa"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pozos_epsas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9095
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pozos_epsas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20970
      sha256: "3bc22eccf4cd4c177538d5bc77c82f44e6d64f36a8edfdf1a36b63b4096493c0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pozos_epsas/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pozos_epsas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pozos_epsas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.219939, -18.97596, -57.788569, -15.885722]
---

# Pozos EPSAS

Pozos EPSAS Municipios Chiquitania

## Ficha técnica

- **Capa original:** `geonode:pozos_epsas_`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_pozos_epsas`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pozos_epsas)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 27
- **Extensión WGS84:** `[-63.219939, -18.97596, -57.788569, -15.885722]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pozos_epsas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_pozos_epsas) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pozos_epsas`).
[^metadata]: Metadatos de geonode:pozos_epsas_ en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pozos_epsas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pozos_epsas/datapackage.json`).
