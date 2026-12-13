---
type: "Dataset"
title: "cranioleucahenricae"
description: "Capa vectorial geonode:cranioleucahenricae de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cranioleucahenricae"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cranioleucahenricae)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cranioleucahenricae/metadata.json"
    title: "Metadatos de geonode:cranioleucahenricae en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cranioleucahenricae/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "cranioleucahenricae"
    alt_label:
      - "geonode:cranioleucahenricae"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cranioleucahenricae"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cranioleucahenricae/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9889
      sha256: "829dde76980ef32a267abe8b6384ed132b2b917e0b99375141d3c59ff59d49b1"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cranioleucahenricae/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 197346
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cranioleucahenricae/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 27633
      sha256: "30383a3577b07e1f314ad4049296ca2a936a1c5610c1e26f63ca74e4219c5d91"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cranioleucahenricae/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cranioleucahenricae/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cranioleucahenricae/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.683328, -17.374998, -66.483327, -15.691664]
---

# cranioleucahenricae

Capa vectorial geonode:cranioleucahenricae de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:cranioleucahenricae`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cranioleucahenricae`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cranioleucahenricae)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 152
- **Extensión WGS84:** `[-68.683328, -17.374998, -66.483327, -15.691664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cranioleucahenricae/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cranioleucahenricae) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cranioleucahenricae`).
[^metadata]: Metadatos de geonode:cranioleucahenricae en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cranioleucahenricae/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cranioleucahenricae/datapackage.json`).
