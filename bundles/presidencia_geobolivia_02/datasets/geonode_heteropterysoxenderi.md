---
type: "Dataset"
title: "heteropterysoxenderi"
description: "Capa vectorial geonode:heteropterysoxenderi de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_heteropterysoxenderi"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_heteropterysoxenderi)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_heteropterysoxenderi/metadata.json"
    title: "Metadatos de geonode:heteropterysoxenderi en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_heteropterysoxenderi/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "heteropterysoxenderi"
    alt_label:
      - "geonode:heteropterysoxenderi"
      - "geodatosbolivia_presidencia_geobolivia_geonode_heteropterysoxenderi"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_heteropterysoxenderi/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3866
      sha256: "1d731a05c1e0ee2afb3042871eaf6e6da2cf5fecbe41b8c96667b7c927fa504e"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_heteropterysoxenderi/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 34680
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_heteropterysoxenderi/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24118
      sha256: "4a8a1847fc0704799b32053ea9db1b8f28dd98ca250234a3e8317144782b78cc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_heteropterysoxenderi/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_heteropterysoxenderi/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_heteropterysoxenderi/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.399994, -16.833331, -67.099994, -16.491664]
---

# heteropterysoxenderi

Capa vectorial geonode:heteropterysoxenderi de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:heteropterysoxenderi`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_heteropterysoxenderi`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_heteropterysoxenderi)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 28
- **Extensión WGS84:** `[-67.399994, -16.833331, -67.099994, -16.491664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_heteropterysoxenderi/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_heteropterysoxenderi) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_heteropterysoxenderi`).
[^metadata]: Metadatos de geonode:heteropterysoxenderi en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_heteropterysoxenderi/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_heteropterysoxenderi/datapackage.json`).
