---
type: "Dataset"
title: "Hylachlorostea"
description: "Capa geográfica publicada en el catálogo local de GeoBolivia."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_hylachlorostea_e5dbb4c5"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_hylachlorostea_e5dbb4c5)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hylachlorostea_e5dbb4c5/metadata.json"
    title: "Metadatos de geonode:hylachlorostea_e5dbb4c5 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hylachlorostea_e5dbb4c5/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Hylachlorostea"
    alt_label:
      - "geonode:hylachlorostea_e5dbb4c5"
      - "geodatosbolivia_planificacion_geobolivia_geonode_hylachlorostea_e5dbb4c5"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_hylachlorostea_e5dbb4c5/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3775
      sha256: "f4a8e666f5a9cb668fb755d5db4f0278d2bdc0fb2abe6dc8c1f275232099b0bb"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_hylachlorostea_e5dbb4c5/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 20675
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_hylachlorostea_e5dbb4c5/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22751
      sha256: "b691c90727a3237b872e6fa447d19feb86870f34590b8a0c99bf1f15f7c2aaac"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hylachlorostea_e5dbb4c5/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hylachlorostea_e5dbb4c5/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hylachlorostea_e5dbb4c5/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.866661, -17.241664, -65.733327, -17.066664]
---

# Hylachlorostea

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:hylachlorostea_e5dbb4c5`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_hylachlorostea_e5dbb4c5`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_hylachlorostea_e5dbb4c5)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 44
- **Extensión WGS84:** `[-65.866661, -17.241664, -65.733327, -17.066664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hylachlorostea_e5dbb4c5/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_hylachlorostea_e5dbb4c5) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_hylachlorostea_e5dbb4c5`).
[^metadata]: Metadatos de geonode:hylachlorostea_e5dbb4c5 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hylachlorostea_e5dbb4c5/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hylachlorostea_e5dbb4c5/datapackage.json`).
