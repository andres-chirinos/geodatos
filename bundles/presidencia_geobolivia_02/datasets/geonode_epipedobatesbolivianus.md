---
type: "Dataset"
title: "epipedobatesbolivianus"
description: "Capa vectorial geonode:epipedobatesbolivianus de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_epipedobatesbolivianus"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_epipedobatesbolivianus)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_epipedobatesbolivianus/metadata.json"
    title: "Metadatos de geonode:epipedobatesbolivianus en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_epipedobatesbolivianus/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "epipedobatesbolivianus"
    alt_label:
      - "geonode:epipedobatesbolivianus"
      - "geodatosbolivia_presidencia_geobolivia_geonode_epipedobatesbolivianus"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_epipedobatesbolivianus/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 62337
      sha256: "209a1d3eb4599cabb0910bd3e6cb6a8d8669aeda591ec1ea2441789fa076994c"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_epipedobatesbolivianus/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1551516
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_epipedobatesbolivianus/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 98017
      sha256: "615b319f5f7d7ab64274a6c4e67894593910923ef0f54d10aaba43bed0f88069"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_epipedobatesbolivianus/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_epipedobatesbolivianus/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_epipedobatesbolivianus/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.083328, -16.124998, -67.158327, -13.783331]
---

# epipedobatesbolivianus

Capa vectorial geonode:epipedobatesbolivianus de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:epipedobatesbolivianus`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_epipedobatesbolivianus`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_epipedobatesbolivianus)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2472
- **Extensión WGS84:** `[-69.083328, -16.124998, -67.158327, -13.783331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_epipedobatesbolivianus/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_epipedobatesbolivianus) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_epipedobatesbolivianus`).
[^metadata]: Metadatos de geonode:epipedobatesbolivianus en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_epipedobatesbolivianus/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_epipedobatesbolivianus/datapackage.json`).
