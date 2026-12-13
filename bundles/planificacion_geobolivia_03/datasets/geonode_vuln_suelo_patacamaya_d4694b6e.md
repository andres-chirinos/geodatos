---
type: "Dataset"
title: "Vuln suelo patacamaya"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vuln_suelo_patacamaya_d4694b6e"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vuln_suelo_patacamaya_d4694b6e)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_suelo_patacamaya_d4694b6e/metadata.json"
    title: "Metadatos de geonode:vuln_suelo_patacamaya_d4694b6e en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_suelo_patacamaya_d4694b6e/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Vuln suelo patacamaya"
    alt_label:
      - "geonode:vuln_suelo_patacamaya_d4694b6e"
      - "geodatosbolivia_planificacion_geobolivia_geonode_vuln_suelo_patacamaya_d4694b6e"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vuln_suelo_patacamaya_d4694b6e/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 22047
      sha256: "4ce341d11fcba61e21a1ac5fbb892750849debe31a66e8ee39277c3587f2aa81"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vuln_suelo_patacamaya_d4694b6e/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 46022
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vuln_suelo_patacamaya_d4694b6e/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 52543
      sha256: "281b323f5da4ffe2062e1a9b579581a6ae1c28b5cb9c8ca13f5d8dc60a6de862"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_suelo_patacamaya_d4694b6e/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_suelo_patacamaya_d4694b6e/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_suelo_patacamaya_d4694b6e/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.107441, -17.32222, -67.7647, -17.082375]
---

# Vuln suelo patacamaya

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:vuln_suelo_patacamaya_d4694b6e`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_vuln_suelo_patacamaya_d4694b6e`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vuln_suelo_patacamaya_d4694b6e)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-68.107441, -17.32222, -67.7647, -17.082375]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_suelo_patacamaya_d4694b6e/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vuln_suelo_patacamaya_d4694b6e) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vuln_suelo_patacamaya_d4694b6e`).
[^metadata]: Metadatos de geonode:vuln_suelo_patacamaya_d4694b6e en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_suelo_patacamaya_d4694b6e/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_suelo_patacamaya_d4694b6e/datapackage.json`).
