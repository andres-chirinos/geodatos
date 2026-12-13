---
type: "Dataset"
title: "sequia_meteorologica_agua"
description: "Capa vectorial geonode:sequia_meteorologica_agua de GeoBolivia en Presidencia archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_sequia_meteorologica_agua"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_sequia_meteorologica_agua)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sequia_meteorologica_agua/metadata.json"
    title: "Metadatos de geonode:sequia_meteorologica_agua en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sequia_meteorologica_agua/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "sequia_meteorologica_agua"
    alt_label:
      - "geonode:sequia_meteorologica_agua"
      - "geodatosbolivia_presidencia_geobolivia_geonode_sequia_meteorologica_agua"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_sequia_meteorologica_agua/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6810175
      sha256: "91c0874b071b5ab9644284dfc8a0cca8ee766616b7f5f3a27dd36c8259e2693b"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_sequia_meteorologica_agua/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 22057111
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sequia_meteorologica_agua/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sequia_meteorologica_agua/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sequia_meteorologica_agua/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# sequia_meteorologica_agua

Capa vectorial geonode:sequia_meteorologica_agua de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:sequia_meteorologica_agua`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_sequia_meteorologica_agua`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_sequia_meteorologica_agua)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 343
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sequia_meteorologica_agua/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_sequia_meteorologica_agua) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_sequia_meteorologica_agua`).
[^metadata]: Metadatos de geonode:sequia_meteorologica_agua en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sequia_meteorologica_agua/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sequia_meteorologica_agua/datapackage.json`).
