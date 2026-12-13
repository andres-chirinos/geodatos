---
type: "Dataset"
title: "andigenacucullata"
description: "Capa vectorial geonode:andigenacucullata de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_andigenacucullata"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_andigenacucullata)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_andigenacucullata/metadata.json"
    title: "Metadatos de geonode:andigenacucullata en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_andigenacucullata/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "andigenacucullata"
    alt_label:
      - "geonode:andigenacucullata"
      - "geodatosbolivia_presidencia_geobolivia_geonode_andigenacucullata"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_andigenacucullata/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 73187
      sha256: "f085d6b0ec9165c5829fce94fedb7a91b5257bbf171dbebb972625fdb8381c8c"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_andigenacucullata/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1953992
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_andigenacucullata/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 103421
      sha256: "c0ca4acaa5187b1e0c986fc711eee124a5f9df3e1eae7a070fdea422d5502c7a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_andigenacucullata/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_andigenacucullata/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_andigenacucullata/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.716661, -17.824998, -64.616661, -13.533331]
---

# andigenacucullata

Capa vectorial geonode:andigenacucullata de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:andigenacucullata`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_andigenacucullata`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_andigenacucullata)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1768
- **Extensión WGS84:** `[-70.716661, -17.824998, -64.616661, -13.533331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_andigenacucullata/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_andigenacucullata) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_andigenacucullata`).
[^metadata]: Metadatos de geonode:andigenacucullata en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_andigenacucullata/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_andigenacucullata/datapackage.json`).
