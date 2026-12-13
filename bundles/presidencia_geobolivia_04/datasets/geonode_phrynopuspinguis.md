---
type: "Dataset"
title: "phrynopuspinguis"
description: "Capa vectorial geonode:phrynopuspinguis de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_phrynopuspinguis"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_phrynopuspinguis)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phrynopuspinguis/metadata.json"
    title: "Metadatos de geonode:phrynopuspinguis en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phrynopuspinguis/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "phrynopuspinguis"
    alt_label:
      - "geonode:phrynopuspinguis"
      - "geodatosbolivia_presidencia_geobolivia_geonode_phrynopuspinguis"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_phrynopuspinguis/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4320
      sha256: "9a707d7d521083ec27c1b85861a5503222e30139510f6ed404a70340f97638ac"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_phrynopuspinguis/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 45276
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_phrynopuspinguis/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25367
      sha256: "eb96f615d09a0c8726922e338b3bff2614522f66ed93ef1752031244fbcf9cb8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phrynopuspinguis/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phrynopuspinguis/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phrynopuspinguis/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.491661, -16.924998, -67.149994, -16.608331]
---

# phrynopuspinguis

Capa vectorial geonode:phrynopuspinguis de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:phrynopuspinguis`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_phrynopuspinguis`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_phrynopuspinguis)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 48
- **Extensión WGS84:** `[-67.491661, -16.924998, -67.149994, -16.608331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phrynopuspinguis/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_phrynopuspinguis) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_phrynopuspinguis`).
[^metadata]: Metadatos de geonode:phrynopuspinguis en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phrynopuspinguis/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phrynopuspinguis/datapackage.json`).
