---
type: "Dataset"
title: "justiciayuyoeensis"
description: "Capa vectorial geonode:justiciayuyoeensis de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_justiciayuyoeensis"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_justiciayuyoeensis)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciayuyoeensis/metadata.json"
    title: "Metadatos de geonode:justiciayuyoeensis en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciayuyoeensis/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "justiciayuyoeensis"
    alt_label:
      - "geonode:justiciayuyoeensis"
      - "geodatosbolivia_presidencia_geobolivia_geonode_justiciayuyoeensis"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_justiciayuyoeensis/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11311
      sha256: "0eb85e33baf960b25dc377021cb536bd3ee0a7763ad717ee892f6b7d528bff3c"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_justiciayuyoeensis/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 202742
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_justiciayuyoeensis/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 37437
      sha256: "6ef1656ec9cc50276a2cb1d38530891b747c71b63223f04fad763692c69badcb"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciayuyoeensis/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciayuyoeensis/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciayuyoeensis/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.683328, -15.408331, -68.116661, -14.474998]
---

# justiciayuyoeensis

Capa vectorial geonode:justiciayuyoeensis de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:justiciayuyoeensis`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_justiciayuyoeensis`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_justiciayuyoeensis)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 284
- **Extensión WGS84:** `[-68.683328, -15.408331, -68.116661, -14.474998]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciayuyoeensis/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_justiciayuyoeensis) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_justiciayuyoeensis`).
[^metadata]: Metadatos de geonode:justiciayuyoeensis en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciayuyoeensis/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciayuyoeensis/datapackage.json`).
