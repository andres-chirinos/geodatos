---
type: "Dataset"
title: "justiciapluriformis"
description: "Capa vectorial geonode:justiciapluriformis de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_justiciapluriformis"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_justiciapluriformis)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciapluriformis/metadata.json"
    title: "Metadatos de geonode:justiciapluriformis en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciapluriformis/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "justiciapluriformis"
    alt_label:
      - "geonode:justiciapluriformis"
      - "geodatosbolivia_presidencia_geobolivia_geonode_justiciapluriformis"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_justiciapluriformis/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 17013
      sha256: "fcb0ac378d448b1172e34bd1c9b9731c5bcb2f93c94fef3e543e8a6ececff000"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_justiciapluriformis/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 382586
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_justiciapluriformis/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 43346
      sha256: "34912bb2af9f3e03e1ab67a2f1fe183165446109567614e5145ea7d803e7e87f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciapluriformis/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciapluriformis/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciapluriformis/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.299994, -17.624998, -66.324994, -16.333331]
---

# justiciapluriformis

Capa vectorial geonode:justiciapluriformis de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:justiciapluriformis`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_justiciapluriformis`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_justiciapluriformis)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 384
- **Extensión WGS84:** `[-67.299994, -17.624998, -66.324994, -16.333331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciapluriformis/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_justiciapluriformis) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_justiciapluriformis`).
[^metadata]: Metadatos de geonode:justiciapluriformis en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciapluriformis/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciapluriformis/datapackage.json`).
