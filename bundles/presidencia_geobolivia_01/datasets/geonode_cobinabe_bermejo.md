---
type: "Dataset"
title: "cobinabe_bermejo"
description: "Capa vectorial geonode:cobinabe_bermejo de GeoBolivia en Presidencia archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cobinabe_bermejo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cobinabe_bermejo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cobinabe_bermejo/metadata.json"
    title: "Metadatos de geonode:cobinabe_bermejo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cobinabe_bermejo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "cobinabe_bermejo"
    alt_label:
      - "geonode:cobinabe_bermejo"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cobinabe_bermejo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cobinabe_bermejo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 262247
      sha256: "9773c9ac906d17470a39cb4a8580c7927a7f430323894c3b57d756836abd353b"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cobinabe_bermejo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 504983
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cobinabe_bermejo/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cobinabe_bermejo/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cobinabe_bermejo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.057329, -22.88018, -63.802915, -21.213589]
---

# cobinabe_bermejo

Capa vectorial geonode:cobinabe_bermejo de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:cobinabe_bermejo`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cobinabe_bermejo`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cobinabe_bermejo)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.057329, -22.88018, -63.802915, -21.213589]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cobinabe_bermejo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cobinabe_bermejo) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cobinabe_bermejo`).
[^metadata]: Metadatos de geonode:cobinabe_bermejo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cobinabe_bermejo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cobinabe_bermejo/datapackage.json`).
