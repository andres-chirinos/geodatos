---
type: "Dataset"
title: "Unidades de Conservación del Oso Andino en Bolivia"
description: "Unidades de Conservación del Oso Andino o jucumari (UCO), muestra la distribución histórica de la especie Tremarctos ornatus a nivel nacional para el desarrollo de acciones de conservación de la misma."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_18_uc_oso"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_18_uc_oso)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_18_uc_oso/metadata.json"
    title: "Metadatos de geonode:18_uc_oso en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_18_uc_oso/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Unidades de Conservación del Oso Andino en Bolivia"
    alt_label:
      - "geonode:18_uc_oso"
      - "geodatosbolivia_presidencia_geobolivia_geonode_18_uc_oso"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_18_uc_oso/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 268893
      sha256: "76981353b9d38cdb79c27546c3991a45f2b8c8fbd3cfac005e50c4ad477df42a"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_18_uc_oso/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 599223
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_18_uc_oso/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 58367
      sha256: "e6d95ab5040fac7dfad33f55b6a5e4bc471b1892758592fbd4550606b397d4af"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_18_uc_oso/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_18_uc_oso/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_18_uc_oso/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.22755, -22.727362, -63.103941, -13.557438]
---

# Unidades de Conservación del Oso Andino en Bolivia

Unidades de Conservación del Oso Andino o jucumari (UCO), muestra la distribución histórica de la especie Tremarctos ornatus a nivel nacional para el desarrollo de acciones de conservación de la misma.

## Ficha técnica

- **Capa original:** `geonode:18_uc_oso`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_18_uc_oso`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_18_uc_oso)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-69.22755, -22.727362, -63.103941, -13.557438]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_18_uc_oso/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_18_uc_oso) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_18_uc_oso`).
[^metadata]: Metadatos de geonode:18_uc_oso en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_18_uc_oso/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_18_uc_oso/datapackage.json`).
