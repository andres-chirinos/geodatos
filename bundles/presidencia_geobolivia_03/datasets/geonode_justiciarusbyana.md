---
type: "Dataset"
title: "justiciarusbyana"
description: "Capa vectorial geonode:justiciarusbyana de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_justiciarusbyana"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_justiciarusbyana)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciarusbyana/metadata.json"
    title: "Metadatos de geonode:justiciarusbyana en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciarusbyana/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "justiciarusbyana"
    alt_label:
      - "geonode:justiciarusbyana"
      - "geodatosbolivia_presidencia_geobolivia_geonode_justiciarusbyana"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_justiciarusbyana/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12618
      sha256: "7a7aa524ec5c14409018d9f980d6a42346eecaead0d806919267778bf47642c1"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_justiciarusbyana/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 275366
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_justiciarusbyana/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 36541
      sha256: "604e42ab0a98c7cde767118727f38f64e46966015a54996c1dbcc78c4a94961a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciarusbyana/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciarusbyana/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciarusbyana/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.924994, -16.924998, -66.558327, -15.941664]
---

# justiciarusbyana

Capa vectorial geonode:justiciarusbyana de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:justiciarusbyana`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_justiciarusbyana`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_justiciarusbyana)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 224
- **Extensión WGS84:** `[-67.924994, -16.924998, -66.558327, -15.941664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciarusbyana/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_justiciarusbyana) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_justiciarusbyana`).
[^metadata]: Metadatos de geonode:justiciarusbyana en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciarusbyana/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciarusbyana/datapackage.json`).
