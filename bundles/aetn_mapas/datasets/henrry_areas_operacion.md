---
type: "Dataset"
title: "AREAS_OPERACION"
description: "ÁREAS OPERACIÓN"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "aetn_mapas"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_aetn_mapas_henrry_areas_operacion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_aetn_mapas_henrry_areas_operacion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/aetn_mapas/henrry_areas_operacion/metadata.json"
    title: "Metadatos de HENRRY:AREAS OPERACION en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/aetn_mapas/henrry_areas_operacion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-16T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "AREAS_OPERACION"
    alt_label:
      - "HENRRY:AREAS OPERACION"
      - "geodatosbolivia_aetn_mapas_henrry_areas_operacion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_aetn_mapas_henrry_areas_operacion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2131305
      sha256: "345b1c44eb92a5c98cc710b559add6943ee490fd9dae3b51ea0f5bd574fab61f"
    - ref: "https://archive.org/download/geodatosbolivia_aetn_mapas_henrry_areas_operacion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7682641
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/aetn_mapas.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/aetn_mapas/henrry_areas_operacion/collection.json"
      format: "application/json"
      publisher:
        name: "Mapas de la Autoridad de Fiscalización de Electricidad y Energía Nuclear"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/aetn_mapas/henrry_areas_operacion/datapackage.json"
      format: "application/json"
      publisher:
        name: "Mapas de la Autoridad de Fiscalización de Electricidad y Energía Nuclear"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/aetn_mapas/henrry_areas_operacion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.6147, -22.8703, -57.7036, -10.5195]
---

# AREAS_OPERACION

ÁREAS OPERACIÓN

## Ficha técnica

- **Capa original:** `HENRRY:AREAS OPERACION`[^metadata]
- **Fuente:** [Mapas de la Autoridad de Fiscalización de Electricidad y Energía Nuclear](../services/aetn_mapas.md)
- **Ítem Archive.org:** [`geodatosbolivia_aetn_mapas_henrry_areas_operacion`](https://archive.org/details/geodatosbolivia_aetn_mapas_henrry_areas_operacion)[^archive]
- **Fecha de archivado:** `2026-11-16`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 220
- **Extensión WGS84:** `[-69.6147, -22.8703, -57.7036, -10.5195]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/aetn_mapas/henrry_areas_operacion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_aetn_mapas_henrry_areas_operacion) (`https://archive.org/details/geodatosbolivia_aetn_mapas_henrry_areas_operacion`).
[^metadata]: Metadatos de HENRRY:AREAS OPERACION en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/aetn_mapas/henrry_areas_operacion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/aetn_mapas/henrry_areas_operacion/datapackage.json`).
