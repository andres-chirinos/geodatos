---
type: "Dataset"
title: "amanzanado zona censal"
description: "amanzanado zona censal"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "ine_idg"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_ine_idg_requerimiento_amanzanado_zona_censal"
    title: "Ítem archivado en Archive.org (geodatosbolivia_ine_idg_requerimiento_amanzanado_zona_censal)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/requerimiento_amanzanado_zona_censal/metadata.json"
    title: "Metadatos de requerimiento:amanzanado zona censal en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/requerimiento_amanzanado_zona_censal/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-25T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "amanzanado zona censal"
    alt_label:
      - "requerimiento:amanzanado zona censal"
      - "geodatosbolivia_ine_idg_requerimiento_amanzanado_zona_censal"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_requerimiento_amanzanado_zona_censal/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5068851
      sha256: "cd6a698e67f5bb710f70fa6438601f0147b42ba2df7a6e75499c2203d5c3dd19"
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_requerimiento_amanzanado_zona_censal/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 51078422
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/ine_idg.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/requerimiento_amanzanado_zona_censal/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/requerimiento_amanzanado_zona_censal/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/requerimiento_amanzanado_zona_censal/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.451142, -22.780452, -57.691165, -10.798909]
---

# amanzanado zona censal

amanzanado zona censal

## Ficha técnica

- **Capa original:** `requerimiento:amanzanado zona censal`[^metadata]
- **Fuente:** [Infraestructura de Datos Geoestadísticos del INE](../services/ine_idg.md)
- **Ítem Archive.org:** [`geodatosbolivia_ine_idg_requerimiento_amanzanado_zona_censal`](https://archive.org/details/geodatosbolivia_ine_idg_requerimiento_amanzanado_zona_censal)[^archive]
- **Fecha de archivado:** `2026-11-25`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4812
- **Extensión WGS84:** `[-69.451142, -22.780452, -57.691165, -10.798909]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/requerimiento_amanzanado_zona_censal/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_ine_idg_requerimiento_amanzanado_zona_censal) (`https://archive.org/details/geodatosbolivia_ine_idg_requerimiento_amanzanado_zona_censal`).
[^metadata]: Metadatos de requerimiento:amanzanado zona censal en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/requerimiento_amanzanado_zona_censal/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/requerimiento_amanzanado_zona_censal/datapackage.json`).
