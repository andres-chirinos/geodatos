---
type: "Dataset"
title: "lepidothrixcoeruleocapilla"
description: "Capa vectorial geonode:lepidothrixcoeruleocapilla de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lepidothrixcoeruleocapilla"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lepidothrixcoeruleocapilla)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lepidothrixcoeruleocapilla/metadata.json"
    title: "Metadatos de geonode:lepidothrixcoeruleocapilla en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lepidothrixcoeruleocapilla/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "lepidothrixcoeruleocapilla"
    alt_label:
      - "geonode:lepidothrixcoeruleocapilla"
      - "geodatosbolivia_presidencia_geobolivia_geonode_lepidothrixcoeruleocapilla"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lepidothrixcoeruleocapilla/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 91428
      sha256: "7081ddb9a294261c3d7d0e765a91af959292a42c8e1d050305988ea0404dc35c"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lepidothrixcoeruleocapilla/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2358420
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lepidothrixcoeruleocapilla/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 117372
      sha256: "e22426143e1ef6f11cde8316a25272483617a5ce0d3027bfd7bd76e1854c4079"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lepidothrixcoeruleocapilla/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lepidothrixcoeruleocapilla/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lepidothrixcoeruleocapilla/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-76.858328, -14.574998, -68.699994, -7.908331]
---

# lepidothrixcoeruleocapilla

Capa vectorial geonode:lepidothrixcoeruleocapilla de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:lepidothrixcoeruleocapilla`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_lepidothrixcoeruleocapilla`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lepidothrixcoeruleocapilla)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2268
- **Extensión WGS84:** `[-76.858328, -14.574998, -68.699994, -7.908331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lepidothrixcoeruleocapilla/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lepidothrixcoeruleocapilla) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lepidothrixcoeruleocapilla`).
[^metadata]: Metadatos de geonode:lepidothrixcoeruleocapilla en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lepidothrixcoeruleocapilla/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lepidothrixcoeruleocapilla/datapackage.json`).
