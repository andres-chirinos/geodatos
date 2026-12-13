---
type: "Dataset"
title: "o3_humedowgs84"
description: "Capa vectorial geonode:o3_humedowgs84 de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_o3_humedowgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_o3_humedowgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_o3_humedowgs84/metadata.json"
    title: "Metadatos de geonode:o3_humedowgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_o3_humedowgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "o3_humedowgs84"
    alt_label:
      - "geonode:o3_humedowgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_o3_humedowgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_o3_humedowgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 20926
      sha256: "a48c7145433e915e0e7c2b1ea10aa265d5254f86f9e4a64733bd4308538b0912"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_o3_humedowgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 70666
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_o3_humedowgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 59499
      sha256: "720e2d7355d5fb35ed08d62e96422a568f061188447a20075d831940aa5e6743"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_o3_humedowgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_o3_humedowgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_o3_humedowgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.174067, -16.608012, -68.018117, -16.435019]
---

# o3_humedowgs84

Capa vectorial geonode:o3_humedowgs84 de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:o3_humedowgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_o3_humedowgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_o3_humedowgs84)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 76
- **Extensión WGS84:** `[-68.174067, -16.608012, -68.018117, -16.435019]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_o3_humedowgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_o3_humedowgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_o3_humedowgs84`).
[^metadata]: Metadatos de geonode:o3_humedowgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_o3_humedowgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_o3_humedowgs84/datapackage.json`).
