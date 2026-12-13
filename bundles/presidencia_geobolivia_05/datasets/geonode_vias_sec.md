---
type: "Dataset"
title: "Mapa de vias secundarias de Bolivia, 2002"
description: "Este mapa representa la distribución geográfica de las vías secundarias de transitabilidad, uniendo las cabeceras municipales entre si y se conectan con una carretera Primaria. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo en el año 2002 a escala…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_vias_sec"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_vias_sec)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_sec/metadata.json"
    title: "Metadatos de geonode:vias_sec en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_sec/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de vias secundarias de Bolivia, 2002"
    alt_label:
      - "geonode:vias_sec"
      - "geodatosbolivia_presidencia_geobolivia_geonode_vias_sec"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_vias_sec/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1264700
      sha256: "dbf8dfa492ea899e34847ea4d88295e5b00f7152198e65c943652d9f591bc3eb"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_vias_sec/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3347504
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_vias_sec/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 379381
      sha256: "da8664265702a08e2981d85e2777a7eb835a881b9beefb623a01bbfd753079c9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_sec/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_sec/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_sec/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.630802, -22.892271, -57.581199, -10.171381]
---

# Mapa de vias secundarias de Bolivia, 2002

Este mapa representa la distribución geográfica de las vías secundarias de transitabilidad, uniendo las cabeceras municipales entre si y se conectan con una carretera Primaria. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo en el año 2002 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:vias_sec`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_vias_sec`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_vias_sec)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5422
- **Extensión WGS84:** `[-69.630802, -22.892271, -57.581199, -10.171381]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_sec/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_vias_sec) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_vias_sec`).
[^metadata]: Metadatos de geonode:vias_sec en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_sec/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_sec/datapackage.json`).
