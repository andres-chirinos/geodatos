---
type: "Dataset"
title: "bufostanlaii"
description: "Capa vectorial geonode:bufostanlaii de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bufostanlaii"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_bufostanlaii)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bufostanlaii/metadata.json"
    title: "Metadatos de geonode:bufostanlaii en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bufostanlaii/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "bufostanlaii"
    alt_label:
      - "geonode:bufostanlaii"
      - "geodatosbolivia_presidencia_geobolivia_geonode_bufostanlaii"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_bufostanlaii/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 78517
      sha256: "c20ceb0ddec48d34efa344d554d7eb08d903e8a2d1675cd406f6eac46cdee5e8"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_bufostanlaii/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1815384
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_bufostanlaii/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 103362
      sha256: "f85e43a2597a96b6783c8dfaba0af5d35b2718804ea3068c65ffbb2a047255a3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bufostanlaii/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bufostanlaii/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bufostanlaii/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.224994, -18.099998, -63.549994, -13.791664]
---

# bufostanlaii

Capa vectorial geonode:bufostanlaii de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:bufostanlaii`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_bufostanlaii`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bufostanlaii)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2732
- **Extensión WGS84:** `[-69.224994, -18.099998, -63.549994, -13.791664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bufostanlaii/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_bufostanlaii) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bufostanlaii`).
[^metadata]: Metadatos de geonode:bufostanlaii en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bufostanlaii/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bufostanlaii/datapackage.json`).
