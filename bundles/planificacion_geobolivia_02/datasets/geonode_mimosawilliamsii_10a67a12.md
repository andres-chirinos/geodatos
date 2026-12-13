---
type: "Dataset"
title: "Mimosawilliamsii"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mimosawilliamsii_10a67a12"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mimosawilliamsii_10a67a12)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mimosawilliamsii_10a67a12/metadata.json"
    title: "Metadatos de geonode:mimosawilliamsii_10a67a12 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mimosawilliamsii_10a67a12/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mimosawilliamsii"
    alt_label:
      - "geonode:mimosawilliamsii_10a67a12"
      - "geodatosbolivia_planificacion_geobolivia_geonode_mimosawilliamsii_10a67a12"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mimosawilliamsii_10a67a12/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2252
      sha256: "8919c3199d0389f3b43b55943412eac5c30c585742a12838c5b84963657a5e17"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mimosawilliamsii_10a67a12/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1628
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mimosawilliamsii_10a67a12/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 16975
      sha256: "97e00a9ca8cc175ee69c3ff1c9e10046adcf9a9513f22a939ea982a5d2bb5e5e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mimosawilliamsii_10a67a12/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mimosawilliamsii_10a67a12/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mimosawilliamsii_10a67a12/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.566661, -14.424998, -67.549994, -14.408331]
---

# Mimosawilliamsii

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:mimosawilliamsii_10a67a12`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_mimosawilliamsii_10a67a12`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mimosawilliamsii_10a67a12)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-67.566661, -14.424998, -67.549994, -14.408331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mimosawilliamsii_10a67a12/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mimosawilliamsii_10a67a12) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mimosawilliamsii_10a67a12`).
[^metadata]: Metadatos de geonode:mimosawilliamsii_10a67a12 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mimosawilliamsii_10a67a12/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mimosawilliamsii_10a67a12/datapackage.json`).
