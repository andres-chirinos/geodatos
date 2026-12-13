---
type: "Dataset"
title: "hyalinobatrachiumbergeri"
description: "Capa vectorial geonode:hyalinobatrachiumbergeri de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_hyalinobatrachiumbergeri"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_hyalinobatrachiumbergeri)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hyalinobatrachiumbergeri/metadata.json"
    title: "Metadatos de geonode:hyalinobatrachiumbergeri en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hyalinobatrachiumbergeri/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "hyalinobatrachiumbergeri"
    alt_label:
      - "geonode:hyalinobatrachiumbergeri"
      - "geodatosbolivia_presidencia_geobolivia_geonode_hyalinobatrachiumbergeri"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_hyalinobatrachiumbergeri/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 97310
      sha256: "569c26c45087f28acffb6155902e55531ea9d21635f98a6372f87b2b84a5afcd"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_hyalinobatrachiumbergeri/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2971136
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_hyalinobatrachiumbergeri/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 121226
      sha256: "5874d1bcbefd0b2a2e2542b77bef24782bb7d4b5402ca46e4954873e5b7f12d6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hyalinobatrachiumbergeri/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hyalinobatrachiumbergeri/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hyalinobatrachiumbergeri/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-74.158328, -17.566664, -64.891661, -12.324998]
---

# hyalinobatrachiumbergeri

Capa vectorial geonode:hyalinobatrachiumbergeri de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:hyalinobatrachiumbergeri`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_hyalinobatrachiumbergeri`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_hyalinobatrachiumbergeri)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1916
- **Extensión WGS84:** `[-74.158328, -17.566664, -64.891661, -12.324998]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hyalinobatrachiumbergeri/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_hyalinobatrachiumbergeri) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_hyalinobatrachiumbergeri`).
[^metadata]: Metadatos de geonode:hyalinobatrachiumbergeri en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hyalinobatrachiumbergeri/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hyalinobatrachiumbergeri/datapackage.json`).
