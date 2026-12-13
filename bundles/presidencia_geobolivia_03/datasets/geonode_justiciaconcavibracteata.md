---
type: "Dataset"
title: "justiciaconcavibracteata"
description: "Capa vectorial geonode:justiciaconcavibracteata de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_justiciaconcavibracteata"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_justiciaconcavibracteata)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciaconcavibracteata/metadata.json"
    title: "Metadatos de geonode:justiciaconcavibracteata en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciaconcavibracteata/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "justiciaconcavibracteata"
    alt_label:
      - "geonode:justiciaconcavibracteata"
      - "geodatosbolivia_presidencia_geobolivia_geonode_justiciaconcavibracteata"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_justiciaconcavibracteata/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 52534
      sha256: "7109ccc7edf178a39c64fcc4f64e1da986e41d2efe00f4be0015ddc02d3de045"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_justiciaconcavibracteata/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1120832
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_justiciaconcavibracteata/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 73262
      sha256: "ef474c3ac641ac5c11b20f3417bdadefcef532566c202ab1418af375b5cc745c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciaconcavibracteata/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciaconcavibracteata/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciaconcavibracteata/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-75.841661, -12.958331, -68.299994, -6.741664]
---

# justiciaconcavibracteata

Capa vectorial geonode:justiciaconcavibracteata de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:justiciaconcavibracteata`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_justiciaconcavibracteata`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_justiciaconcavibracteata)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1424
- **Extensión WGS84:** `[-75.841661, -12.958331, -68.299994, -6.741664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciaconcavibracteata/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_justiciaconcavibracteata) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_justiciaconcavibracteata`).
[^metadata]: Metadatos de geonode:justiciaconcavibracteata en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciaconcavibracteata/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciaconcavibracteata/datapackage.json`).
