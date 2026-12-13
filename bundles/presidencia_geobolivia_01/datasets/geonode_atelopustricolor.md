---
type: "Dataset"
title: "atelopustricolor"
description: "Capa vectorial geonode:atelopustricolor de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_atelopustricolor"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_atelopustricolor)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_atelopustricolor/metadata.json"
    title: "Metadatos de geonode:atelopustricolor en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_atelopustricolor/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "atelopustricolor"
    alt_label:
      - "geonode:atelopustricolor"
      - "geodatosbolivia_presidencia_geobolivia_geonode_atelopustricolor"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_atelopustricolor/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 80177
      sha256: "185149c889b3e55aee47ee19a9988901d9e021d076aa65a689e497891d115242"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_atelopustricolor/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2110596
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_atelopustricolor/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 109962
      sha256: "ab53536a7e4f5f760c3e498f6cef81950771ca96872fda6e0d57e2f1f980df2c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_atelopustricolor/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_atelopustricolor/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_atelopustricolor/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-72.008328, -17.716664, -64.374994, -12.566664]
---

# atelopustricolor

Capa vectorial geonode:atelopustricolor de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:atelopustricolor`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_atelopustricolor`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_atelopustricolor)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1948
- **Extensión WGS84:** `[-72.008328, -17.716664, -64.374994, -12.566664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_atelopustricolor/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_atelopustricolor) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_atelopustricolor`).
[^metadata]: Metadatos de geonode:atelopustricolor en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_atelopustricolor/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_atelopustricolor/datapackage.json`).
