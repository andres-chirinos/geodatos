---
type: "Dataset"
title: "pedidos_sfv"
description: "Capa vectorial geonode:pedidos_sfv de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pedidos_sfv"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_pedidos_sfv)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pedidos_sfv/metadata.json"
    title: "Metadatos de geonode:pedidos_sfv en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pedidos_sfv/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "pedidos_sfv"
    alt_label:
      - "geonode:pedidos_sfv"
      - "geodatosbolivia_presidencia_geobolivia_geonode_pedidos_sfv"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pedidos_sfv/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 295595
      sha256: "40532583617758a787dd0da6ceecda46d18028ea21201bc0c6675167232b24b1"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pedidos_sfv/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2174854
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pedidos_sfv/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 138496
      sha256: "1115175d4f047ed076dcdb63c86d1541f67fc4ce5b65a3c0b0e1d4357f6ddd1c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pedidos_sfv/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pedidos_sfv/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pedidos_sfv/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.526204, -21.489352, -64.089582, -17.308252]
---

# pedidos_sfv

Capa vectorial geonode:pedidos_sfv de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:pedidos_sfv`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_pedidos_sfv`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pedidos_sfv)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5683
- **Extensión WGS84:** `[-68.526204, -21.489352, -64.089582, -17.308252]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pedidos_sfv/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_pedidos_sfv) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pedidos_sfv`).
[^metadata]: Metadatos de geonode:pedidos_sfv en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pedidos_sfv/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pedidos_sfv/datapackage.json`).
