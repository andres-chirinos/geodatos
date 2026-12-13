---
type: "Dataset"
title: "chirimoya"
description: "Capa vectorial geonode:chirimoya de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_chirimoya"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_chirimoya)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_chirimoya/metadata.json"
    title: "Metadatos de geonode:chirimoya en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_chirimoya/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "chirimoya"
    alt_label:
      - "geonode:chirimoya"
      - "geodatosbolivia_presidencia_geobolivia_geonode_chirimoya"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_chirimoya/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 183709
      sha256: "0126832a630987668349f360707bfa8a1b5b30151acb2600406ea5016c310566"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_chirimoya/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 396772
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_chirimoya/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 44267
      sha256: "9cec7b9306c825099043d0a84faaab1b312dd6678f2653b514e4d8ac29d5a9a9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_chirimoya/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_chirimoya/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_chirimoya/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.968776, -18.544004, -64.042709, -15.196227]
---

# chirimoya

Capa vectorial geonode:chirimoya de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:chirimoya`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_chirimoya`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_chirimoya)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 11
- **Extensión WGS84:** `[-68.968776, -18.544004, -64.042709, -15.196227]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_chirimoya/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_chirimoya) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_chirimoya`).
[^metadata]: Metadatos de geonode:chirimoya en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_chirimoya/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_chirimoya/datapackage.json`).
