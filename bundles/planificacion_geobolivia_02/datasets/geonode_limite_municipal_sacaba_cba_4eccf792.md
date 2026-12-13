---
type: "Dataset"
title: "Límite del Gobierno Autónomo Municipal de Sacaba Departamento de Cochabamba, Bolivia"
description: "Límite referencial del Gobierno Autónomo Municipal de Sacaba del departamento de Cochabamba."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_limite_municipal_sacaba_cba_4eccf792"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_limite_municipal_sacaba_cba_4eccf792)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limite_municipal_sacaba_cba_4eccf792/metadata.json"
    title: "Metadatos de geonode:limite_municipal_sacaba_cba_4eccf792 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limite_municipal_sacaba_cba_4eccf792/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Límite del Gobierno Autónomo Municipal de Sacaba Departamento de Cochabamba, Bolivia"
    alt_label:
      - "geonode:limite_municipal_sacaba_cba_4eccf792"
      - "geodatosbolivia_planificacion_geobolivia_geonode_limite_municipal_sacaba_cba_4eccf792"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_limite_municipal_sacaba_cba_4eccf792/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 16842
      sha256: "9a8d9fcc042a9b0b7db85f9fc5512dc49ecc4bb9c2f5c901c42258ed5fc1f1b8"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_limite_municipal_sacaba_cba_4eccf792/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 34933
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_limite_municipal_sacaba_cba_4eccf792/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26988
      sha256: "9f36764054e396777fc0172fdc76f37ea103deeac09537db0d09d322889b56fd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limite_municipal_sacaba_cba_4eccf792/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limite_municipal_sacaba_cba_4eccf792/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limite_municipal_sacaba_cba_4eccf792/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.257295, -17.510496, -65.690858, -16.762685]
---

# Límite del Gobierno Autónomo Municipal de Sacaba Departamento de Cochabamba, Bolivia

Límite referencial del Gobierno Autónomo Municipal de Sacaba del departamento de Cochabamba.

## Ficha técnica

- **Capa original:** `geonode:limite_municipal_sacaba_cba_4eccf792`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_limite_municipal_sacaba_cba_4eccf792`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_limite_municipal_sacaba_cba_4eccf792)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-66.257295, -17.510496, -65.690858, -16.762685]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limite_municipal_sacaba_cba_4eccf792/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_limite_municipal_sacaba_cba_4eccf792) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_limite_municipal_sacaba_cba_4eccf792`).
[^metadata]: Metadatos de geonode:limite_municipal_sacaba_cba_4eccf792 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limite_municipal_sacaba_cba_4eccf792/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limite_municipal_sacaba_cba_4eccf792/datapackage.json`).
