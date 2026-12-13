---
type: "Dataset"
title: "PLANTA_GENERACION"
description: "Información gráfica puntual de la ubicación de las plantas de generación de electricidad en Bolivia, se dividen principalmente en unidades termoeléctricas, hidroeléctricas y de energía renovable no convencional (solar y eólica), operadas por diferentes Empresas públicas y privadas, mismas que son p…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "aetn_mapas"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_aetn_mapas_henrry_planta_generacion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_aetn_mapas_henrry_planta_generacion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/aetn_mapas/henrry_planta_generacion/metadata.json"
    title: "Metadatos de HENRRY:PLANTA GENERACION en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/aetn_mapas/henrry_planta_generacion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-16T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "PLANTA_GENERACION"
    alt_label:
      - "HENRRY:PLANTA GENERACION"
      - "geodatosbolivia_aetn_mapas_henrry_planta_generacion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_aetn_mapas_henrry_planta_generacion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9038
      sha256: "e3f8817ca8605bf44f59f857a68831fc9f03e5f9b3a8c67ae7774bf8a0c6e1ca"
    - ref: "https://archive.org/download/geodatosbolivia_aetn_mapas_henrry_planta_generacion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 36315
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/aetn_mapas/henrry_planta_generacion/collection.json"
      format: "application/json"
      publisher:
        name: "Mapas de la Autoridad de Fiscalización de Electricidad y Energía Nuclear"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/aetn_mapas/henrry_planta_generacion/datapackage.json"
      format: "application/json"
      publisher:
        name: "Mapas de la Autoridad de Fiscalización de Electricidad y Energía Nuclear"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/aetn_mapas/henrry_planta_generacion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.7709, -22.4341, -57.7484, -10.5368]
---

# PLANTA_GENERACION

Información gráfica puntual de la ubicación de las plantas de generación de electricidad en Bolivia, se dividen principalmente en unidades termoeléctricas, hidroeléctricas y de energía renovable no convencional (solar y eólica), operadas por diferentes Empresas públicas y privadas, mismas que son parte del sistema interconectado nacional y los sistemas aislados, proyección geográfica, Bolivia

## Ficha técnica

- **Capa original:** `HENRRY:PLANTA GENERACION`[^metadata]
- **Fuente:** [Mapas de la Autoridad de Fiscalización de Electricidad y Energía Nuclear](../services/aetn_mapas.md)
- **Ítem Archive.org:** [`geodatosbolivia_aetn_mapas_henrry_planta_generacion`](https://archive.org/details/geodatosbolivia_aetn_mapas_henrry_planta_generacion)[^archive]
- **Fecha de archivado:** `2026-11-16`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 89
- **Extensión WGS84:** `[-68.7709, -22.4341, -57.7484, -10.5368]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/aetn_mapas/henrry_planta_generacion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_aetn_mapas_henrry_planta_generacion) (`https://archive.org/details/geodatosbolivia_aetn_mapas_henrry_planta_generacion`).
[^metadata]: Metadatos de HENRRY:PLANTA GENERACION en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/aetn_mapas/henrry_planta_generacion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/aetn_mapas/henrry_planta_generacion/datapackage.json`).
