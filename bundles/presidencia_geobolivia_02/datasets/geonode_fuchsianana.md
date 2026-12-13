---
type: "Dataset"
title: "fuchsianana"
description: "Capa vectorial geonode:fuchsianana de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_fuchsianana"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_fuchsianana)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fuchsianana/metadata.json"
    title: "Metadatos de geonode:fuchsianana en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fuchsianana/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "fuchsianana"
    alt_label:
      - "geonode:fuchsianana"
      - "geodatosbolivia_presidencia_geobolivia_geonode_fuchsianana"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_fuchsianana/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7464
      sha256: "5dc659b5adfc6a92ace16f3739cbf2607dc423ff7744a288b863bd92e5f422cb"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_fuchsianana/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 126772
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_fuchsianana/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24967
      sha256: "b0a0233dba094a3dc845148d7baa829aa0bebd9678140080544952fc96e0ddcf"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fuchsianana/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fuchsianana/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fuchsianana/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.724994, -17.866664, -64.174994, -16.366664]
---

# fuchsianana

Capa vectorial geonode:fuchsianana de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:fuchsianana`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_fuchsianana`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_fuchsianana)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 44
- **Extensión WGS84:** `[-66.724994, -17.866664, -64.174994, -16.366664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fuchsianana/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_fuchsianana) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_fuchsianana`).
[^metadata]: Metadatos de geonode:fuchsianana en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fuchsianana/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fuchsianana/datapackage.json`).
