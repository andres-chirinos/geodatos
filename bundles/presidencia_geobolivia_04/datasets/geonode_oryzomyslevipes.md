---
type: "Dataset"
title: "oryzomyslevipes"
description: "Capa vectorial geonode:oryzomyslevipes de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_oryzomyslevipes"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_oryzomyslevipes)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oryzomyslevipes/metadata.json"
    title: "Metadatos de geonode:oryzomyslevipes en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oryzomyslevipes/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "oryzomyslevipes"
    alt_label:
      - "geonode:oryzomyslevipes"
      - "geodatosbolivia_presidencia_geobolivia_geonode_oryzomyslevipes"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_oryzomyslevipes/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 95531
      sha256: "3d0b0874fbf851cdf24fc81bc0187ef26825871309f29cfc5fff5f313f390719"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_oryzomyslevipes/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2174884
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_oryzomyslevipes/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 102912
      sha256: "6721678dab3bac9af9da6d8654c66f55a2c05dcde094191b5c044dec544e2c29"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oryzomyslevipes/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oryzomyslevipes/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oryzomyslevipes/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-73.924994, -18.733331, -63.774994, -11.383331]
---

# oryzomyslevipes

Capa vectorial geonode:oryzomyslevipes de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:oryzomyslevipes`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_oryzomyslevipes`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_oryzomyslevipes)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2744
- **Extensión WGS84:** `[-73.924994, -18.733331, -63.774994, -11.383331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oryzomyslevipes/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_oryzomyslevipes) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_oryzomyslevipes`).
[^metadata]: Metadatos de geonode:oryzomyslevipes en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oryzomyslevipes/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oryzomyslevipes/datapackage.json`).
