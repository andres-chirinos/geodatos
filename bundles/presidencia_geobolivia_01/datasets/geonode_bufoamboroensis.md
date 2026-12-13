---
type: "Dataset"
title: "bufoamboroensis"
description: "Capa vectorial geonode:bufoamboroensis de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bufoamboroensis"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_bufoamboroensis)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bufoamboroensis/metadata.json"
    title: "Metadatos de geonode:bufoamboroensis en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bufoamboroensis/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "bufoamboroensis"
    alt_label:
      - "geonode:bufoamboroensis"
      - "geodatosbolivia_presidencia_geobolivia_geonode_bufoamboroensis"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_bufoamboroensis/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3696
      sha256: "822841a724c6ffcc32e6f5f48d6128173c9472404f9e9281161795ae96f798bb"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_bufoamboroensis/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 22124
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_bufoamboroensis/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25240
      sha256: "f0e70eef43839e070e53fbc3156ffebbbd9c45e03b031143946fec11fffce368"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bufoamboroensis/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bufoamboroensis/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bufoamboroensis/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.791661, -17.824998, -64.583327, -17.633331]
---

# bufoamboroensis

Capa vectorial geonode:bufoamboroensis de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:bufoamboroensis`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_bufoamboroensis`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bufoamboroensis)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 32
- **Extensión WGS84:** `[-64.791661, -17.824998, -64.583327, -17.633331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bufoamboroensis/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_bufoamboroensis) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bufoamboroensis`).
[^metadata]: Metadatos de geonode:bufoamboroensis en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bufoamboroensis/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bufoamboroensis/datapackage.json`).
