---
type: "Dataset"
title: "ilextrichoclada"
description: "Capa vectorial geonode:ilextrichoclada de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ilextrichoclada"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ilextrichoclada)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ilextrichoclada/metadata.json"
    title: "Metadatos de geonode:ilextrichoclada en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ilextrichoclada/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "ilextrichoclada"
    alt_label:
      - "geonode:ilextrichoclada"
      - "geodatosbolivia_presidencia_geobolivia_geonode_ilextrichoclada"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ilextrichoclada/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 28961
      sha256: "37fcbe888137a48547782362df53fce5c21b1dde9faa2679ec23fca969d5aa27"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ilextrichoclada/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 673914
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ilextrichoclada/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 54103
      sha256: "a37f72a3067943cc25b909af249b78b840a7d9a44bcd891873830fed657dab28"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ilextrichoclada/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ilextrichoclada/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ilextrichoclada/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.091661, -18.116664, -63.741661, -15.824998]
---

# ilextrichoclada

Capa vectorial geonode:ilextrichoclada de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:ilextrichoclada`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_ilextrichoclada`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ilextrichoclada)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 624
- **Extensión WGS84:** `[-68.091661, -18.116664, -63.741661, -15.824998]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ilextrichoclada/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ilextrichoclada) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ilextrichoclada`).
[^metadata]: Metadatos de geonode:ilextrichoclada en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ilextrichoclada/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ilextrichoclada/datapackage.json`).
