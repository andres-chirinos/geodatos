---
type: "Dataset"
title: "Vuln disponilidadagua huarina"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vuln_disponilidadagua_huarina_eea6b516"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vuln_disponilidadagua_huarina_eea6b516)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_disponilidadagua_huarina_eea6b516/metadata.json"
    title: "Metadatos de geonode:vuln_disponilidadagua_huarina_eea6b516 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_disponilidadagua_huarina_eea6b516/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Vuln disponilidadagua huarina"
    alt_label:
      - "geonode:vuln_disponilidadagua_huarina_eea6b516"
      - "geodatosbolivia_planificacion_geobolivia_geonode_vuln_disponilidadagua_huarina_eea6b516"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vuln_disponilidadagua_huarina_eea6b516/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 48385
      sha256: "a9513afac1d04726f50770594a3e68958d93848a886fa74b8d87b0c26acb11d4"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vuln_disponilidadagua_huarina_eea6b516/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 193848
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vuln_disponilidadagua_huarina_eea6b516/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 52460
      sha256: "acee3fa5e9e6694a4d1b524f7c1120a927564acb04b7105da430098602972944"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_disponilidadagua_huarina_eea6b516/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_disponilidadagua_huarina_eea6b516/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_disponilidadagua_huarina_eea6b516/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.701023, -16.254474, -68.509273, -16.081816]
---

# Vuln disponilidadagua huarina

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:vuln_disponilidadagua_huarina_eea6b516`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_vuln_disponilidadagua_huarina_eea6b516`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vuln_disponilidadagua_huarina_eea6b516)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7
- **Extensión WGS84:** `[-68.701023, -16.254474, -68.509273, -16.081816]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_disponilidadagua_huarina_eea6b516/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vuln_disponilidadagua_huarina_eea6b516) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vuln_disponilidadagua_huarina_eea6b516`).
[^metadata]: Metadatos de geonode:vuln_disponilidadagua_huarina_eea6b516 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_disponilidadagua_huarina_eea6b516/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_disponilidadagua_huarina_eea6b516/datapackage.json`).
