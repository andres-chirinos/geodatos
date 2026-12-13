---
type: "Dataset"
title: "Siphocampylus subcordatus"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_siphocampylussubcordatus_48aed496"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_siphocampylussubcordatus_48aed496)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_siphocampylussubcordatus_48aed496/metadata.json"
    title: "Metadatos de geonode:siphocampylussubcordatus_48aed496 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_siphocampylussubcordatus_48aed496/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Siphocampylus subcordatus"
    alt_label:
      - "geonode:siphocampylussubcordatus_48aed496"
      - "geodatosbolivia_planificacion_geobolivia_geonode_siphocampylussubcordatus_48aed496"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_siphocampylussubcordatus_48aed496/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3298
      sha256: "0ba4a4a65d217dd548ccb1d3fc00ec41527332d390274ad886793fb23f4e6cf2"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_siphocampylussubcordatus_48aed496/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7408
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_siphocampylussubcordatus_48aed496/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18413
      sha256: "6dd8d5e9f486897c90c34660d51d3436a71fd61dce2364c816c5b4b4d238de5f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_siphocampylussubcordatus_48aed496/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_siphocampylussubcordatus_48aed496/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_siphocampylussubcordatus_48aed496/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.466661, -15.324998, -68.174994, -14.633331]
---

# Siphocampylus subcordatus

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:siphocampylussubcordatus_48aed496`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_siphocampylussubcordatus_48aed496`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_siphocampylussubcordatus_48aed496)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-68.466661, -15.324998, -68.174994, -14.633331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_siphocampylussubcordatus_48aed496/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_siphocampylussubcordatus_48aed496) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_siphocampylussubcordatus_48aed496`).
[^metadata]: Metadatos de geonode:siphocampylussubcordatus_48aed496 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_siphocampylussubcordatus_48aed496/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_siphocampylussubcordatus_48aed496/datapackage.json`).
