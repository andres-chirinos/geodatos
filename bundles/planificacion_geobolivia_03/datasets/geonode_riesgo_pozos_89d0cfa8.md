---
type: "Dataset"
title: "Riesgo de Sequía Pozos de Agua, Bolivia (2020)"
description: "Información de los municipios que tienen riesgo alto y medio de sequía con pozos de agua en el territorio nacional. Información obtenida del Viceministerio de Defensa Civil de fecha 30 de agosto del 2020."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_riesgo_pozos_89d0cfa8"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_riesgo_pozos_89d0cfa8)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_pozos_89d0cfa8/metadata.json"
    title: "Metadatos de geonode:riesgo_pozos_89d0cfa8 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_pozos_89d0cfa8/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Riesgo de Sequía Pozos de Agua, Bolivia (2020)"
    alt_label:
      - "geonode:riesgo_pozos_89d0cfa8"
      - "geodatosbolivia_planificacion_geobolivia_geonode_riesgo_pozos_89d0cfa8"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_riesgo_pozos_89d0cfa8/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2069903
      sha256: "6a1fa12fc2d9f8258b770025926941754c565584367aa1c56a55f080ae33c274"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_riesgo_pozos_89d0cfa8/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5616798
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_riesgo_pozos_89d0cfa8/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 347403
      sha256: "8686f38ee98714b85866c58e5129f3d62f64d1395d46596ea2cc6f986469f3f1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_pozos_89d0cfa8/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_pozos_89d0cfa8/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_pozos_89d0cfa8/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.468521, -22.336825, -57.454434, -10.381218]
---

# Riesgo de Sequía Pozos de Agua, Bolivia (2020)

Información de los municipios que tienen riesgo alto y medio de sequía con pozos de agua en el territorio nacional. Información obtenida del Viceministerio de Defensa Civil de fecha 30 de agosto del 2020.

## Ficha técnica

- **Capa original:** `geonode:riesgo_pozos_89d0cfa8`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_riesgo_pozos_89d0cfa8`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_riesgo_pozos_89d0cfa8)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 70
- **Extensión WGS84:** `[-69.468521, -22.336825, -57.454434, -10.381218]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_pozos_89d0cfa8/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_riesgo_pozos_89d0cfa8) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_riesgo_pozos_89d0cfa8`).
[^metadata]: Metadatos de geonode:riesgo_pozos_89d0cfa8 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_pozos_89d0cfa8/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_pozos_89d0cfa8/datapackage.json`).
