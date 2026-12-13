---
type: "Dataset"
title: "justiciachapareensis"
description: "Capa vectorial geonode:justiciachapareensis de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_justiciachapareensis"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_justiciachapareensis)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciachapareensis/metadata.json"
    title: "Metadatos de geonode:justiciachapareensis en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciachapareensis/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "justiciachapareensis"
    alt_label:
      - "geonode:justiciachapareensis"
      - "geodatosbolivia_presidencia_geobolivia_geonode_justiciachapareensis"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_justiciachapareensis/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3154
      sha256: "2542e1f3574e25d6dbfab735796470cf4ee0625dcae4212a6da5c8b33694f625"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_justiciachapareensis/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 12872
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_justiciachapareensis/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22853
      sha256: "a1cedab1e934432d0ace1ff25890843f69c820a415489f67afd91690d4e587ba"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciachapareensis/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciachapareensis/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciachapareensis/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.624994, -17.166664, -65.433327, -17.016664]
---

# justiciachapareensis

Capa vectorial geonode:justiciachapareensis de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:justiciachapareensis`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_justiciachapareensis`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_justiciachapareensis)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 12
- **Extensión WGS84:** `[-65.624994, -17.166664, -65.433327, -17.016664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciachapareensis/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_justiciachapareensis) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_justiciachapareensis`).
[^metadata]: Metadatos de geonode:justiciachapareensis en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciachapareensis/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciachapareensis/datapackage.json`).
