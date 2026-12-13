---
type: "Dataset"
title: "hylopezusauricularis"
description: "Capa vectorial geonode:hylopezusauricularis de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_hylopezusauricularis"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_hylopezusauricularis)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hylopezusauricularis/metadata.json"
    title: "Metadatos de geonode:hylopezusauricularis en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hylopezusauricularis/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "hylopezusauricularis"
    alt_label:
      - "geonode:hylopezusauricularis"
      - "geodatosbolivia_presidencia_geobolivia_geonode_hylopezusauricularis"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_hylopezusauricularis/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6092
      sha256: "d26580bd8c3f70b3cbf21b98e505fb1183e5369d16b913db50be8f9ba2a68815"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_hylopezusauricularis/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 76904
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_hylopezusauricularis/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 27434
      sha256: "b17c11a1445ee0a86ce92b32d463d4f915546a6c9aa3b18634b171889e1b955f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hylopezusauricularis/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hylopezusauricularis/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hylopezusauricularis/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.441661, -11.366664, -65.541661, -10.491664]
---

# hylopezusauricularis

Capa vectorial geonode:hylopezusauricularis de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:hylopezusauricularis`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_hylopezusauricularis`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_hylopezusauricularis)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 84
- **Extensión WGS84:** `[-66.441661, -11.366664, -65.541661, -10.491664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hylopezusauricularis/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_hylopezusauricularis) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_hylopezusauricularis`).
[^metadata]: Metadatos de geonode:hylopezusauricularis en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hylopezusauricularis/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hylopezusauricularis/datapackage.json`).
