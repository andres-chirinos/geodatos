---
type: "Dataset"
title: "Infoturs, 2025 (TD)"
description: "Información geoespacial sobre la ubicación y características de la \"Red nacional de oficinas de información turística de Bolivia (Infotours)\" en diferentes ciudades y departamentos de Bolivia. Incluye datos relacionados como entidad que lo administra, distancia desde el Km, Material disponible y eq…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_infotour_2025_debbcaf3"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_infotour_2025_debbcaf3)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_infotour_2025_debbcaf3/metadata.json"
    title: "Metadatos de geonode:infotour_2025_debbcaf3 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_infotour_2025_debbcaf3/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Infoturs, 2025 (TD)"
    alt_label:
      - "geonode:infotour_2025_debbcaf3"
      - "geodatosbolivia_planificacion_geobolivia_geonode_infotour_2025_debbcaf3"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_infotour_2025_debbcaf3/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6587
      sha256: "1cac85f9c554f8fbae4d0a7542e42c7a36e64c56f781c095d9f2ddbb146c2097"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_infotour_2025_debbcaf3/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 13510
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_infotour_2025_debbcaf3/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21689
      sha256: "109107934dfe741b38f54d453cd5de9db364006b06a9d96e49957538280a39a4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_infotour_2025_debbcaf3/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_infotour_2025_debbcaf3/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_infotour_2025_debbcaf3/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.175906, -21.547121, -63.140796, -14.836763]
---

# Infoturs, 2025 (TD)

Información geoespacial sobre la ubicación y características de la "Red nacional de oficinas de información turística de Bolivia (Infotours)" en diferentes ciudades y departamentos de Bolivia. Incluye datos relacionados como entidad que lo administra, distancia desde el Km, Material disponible y equipamiento. La información proviene del Viceministerio de Turismo (VICE-TURISMO).

## Ficha técnica

- **Capa original:** `geonode:infotour_2025_debbcaf3`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_infotour_2025_debbcaf3`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_infotour_2025_debbcaf3)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 27
- **Extensión WGS84:** `[-68.175906, -21.547121, -63.140796, -14.836763]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_infotour_2025_debbcaf3/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_infotour_2025_debbcaf3) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_infotour_2025_debbcaf3`).
[^metadata]: Metadatos de geonode:infotour_2025_debbcaf3 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_infotour_2025_debbcaf3/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_infotour_2025_debbcaf3/datapackage.json`).
