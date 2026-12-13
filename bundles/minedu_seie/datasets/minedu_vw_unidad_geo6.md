---
type: "Dataset"
title: "vw_unidad_geo6"
description: "Capa vectorial minedu:vw_unidad_geo6 de Sistema de Estadísticas e Indicadores Educativos (SEIE) del Ministerio de Educación archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "minedu_seie"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_minedu_seie_minedu_vw_unidad_geo6"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minedu_seie_minedu_vw_unidad_geo6)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minedu_seie/minedu_vw_unidad_geo6/metadata.json"
    title: "Metadatos de minedu:vw_unidad_geo6 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minedu_seie/minedu_vw_unidad_geo6/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "vw_unidad_geo6"
    alt_label:
      - "minedu:vw_unidad_geo6"
      - "geodatosbolivia_minedu_seie_minedu_vw_unidad_geo6"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minedu_seie_minedu_vw_unidad_geo6/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 861689
      sha256: "97c950e378f10e34120d33c40652f7b7ca1c63dfa1e69329f2038330c6f7a60e"
    - ref: "https://archive.org/download/geodatosbolivia_minedu_seie_minedu_vw_unidad_geo6/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 13262289
    - ref: "https://archive.org/download/geodatosbolivia_minedu_seie_minedu_vw_unidad_geo6/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 133757
      sha256: "9e1b7d61cd13ebc9dfac82da2c99333aa1f50a04197d58fbfffd60cb0a2a6629"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/minedu_seie.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minedu_seie/minedu_vw_unidad_geo6/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Estadísticas e Indicadores Educativos (SEIE) del Ministerio de Educación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minedu_seie/minedu_vw_unidad_geo6/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Estadísticas e Indicadores Educativos (SEIE) del Ministerio de Educación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minedu_seie/minedu_vw_unidad_geo6/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.564774, -89.809556, 117.158203, 84.770528]
---

# vw_unidad_geo6

Capa vectorial minedu:vw_unidad_geo6 de Sistema de Estadísticas e Indicadores Educativos (SEIE) del Ministerio de Educación archivada en Archive.org.

## Ficha técnica

- **Capa original:** `minedu:vw_unidad_geo6`[^metadata]
- **Fuente:** [Sistema de Estadísticas e Indicadores Educativos (SEIE) del Ministerio de Educación](../services/minedu_seie.md)
- **Ítem Archive.org:** [`geodatosbolivia_minedu_seie_minedu_vw_unidad_geo6`](https://archive.org/details/geodatosbolivia_minedu_seie_minedu_vw_unidad_geo6)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:3857`
- **Número de entidades:** 16042
- **Extensión WGS84:** `[-69.564774, -89.809556, 117.158203, 84.770528]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minedu_seie/minedu_vw_unidad_geo6/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minedu_seie_minedu_vw_unidad_geo6) (`https://archive.org/details/geodatosbolivia_minedu_seie_minedu_vw_unidad_geo6`).
[^metadata]: Metadatos de minedu:vw_unidad_geo6 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minedu_seie/minedu_vw_unidad_geo6/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minedu_seie/minedu_vw_unidad_geo6/datapackage.json`).
