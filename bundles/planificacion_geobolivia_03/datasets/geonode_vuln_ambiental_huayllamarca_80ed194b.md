---
type: "Dataset"
title: "Vuln ambiental huayllamarca"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vuln_ambiental_huayllamarca_80ed194b"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vuln_ambiental_huayllamarca_80ed194b)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_ambiental_huayllamarca_80ed194b/metadata.json"
    title: "Metadatos de geonode:vuln_ambiental_huayllamarca_80ed194b en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_ambiental_huayllamarca_80ed194b/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Vuln ambiental huayllamarca"
    alt_label:
      - "geonode:vuln_ambiental_huayllamarca_80ed194b"
      - "geodatosbolivia_planificacion_geobolivia_geonode_vuln_ambiental_huayllamarca_80ed194b"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vuln_ambiental_huayllamarca_80ed194b/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 63840
      sha256: "c94f0e9b32b3f611404bc519d28f04dcae436adcfd86f1233543181ee00cd0a9"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vuln_ambiental_huayllamarca_80ed194b/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 205405
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vuln_ambiental_huayllamarca_80ed194b/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 70491
      sha256: "ecd628850813e1d7cf6281613835f301ac13a43df7ce738aa2a555ff3a056811"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_ambiental_huayllamarca_80ed194b/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_ambiental_huayllamarca_80ed194b/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_ambiental_huayllamarca_80ed194b/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.05525, -18.084202, -67.584392, -17.722867]
---

# Vuln ambiental huayllamarca

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:vuln_ambiental_huayllamarca_80ed194b`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_vuln_ambiental_huayllamarca_80ed194b`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vuln_ambiental_huayllamarca_80ed194b)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 71
- **Extensión WGS84:** `[-68.05525, -18.084202, -67.584392, -17.722867]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_ambiental_huayllamarca_80ed194b/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vuln_ambiental_huayllamarca_80ed194b) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vuln_ambiental_huayllamarca_80ed194b`).
[^metadata]: Metadatos de geonode:vuln_ambiental_huayllamarca_80ed194b en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_ambiental_huayllamarca_80ed194b/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_ambiental_huayllamarca_80ed194b/datapackage.json`).
