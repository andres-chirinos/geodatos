---
type: "Dataset"
title: "eleutherodactylusolivaceus"
description: "Capa vectorial geonode:eleutherodactylusolivaceus de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_eleutherodactylusolivaceus"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_eleutherodactylusolivaceus)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eleutherodactylusolivaceus/metadata.json"
    title: "Metadatos de geonode:eleutherodactylusolivaceus en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eleutherodactylusolivaceus/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "eleutherodactylusolivaceus"
    alt_label:
      - "geonode:eleutherodactylusolivaceus"
      - "geodatosbolivia_presidencia_geobolivia_geonode_eleutherodactylusolivaceus"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_eleutherodactylusolivaceus/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 14783
      sha256: "a39806a1812101291da3a51c5064eb6f47a0afc3826bc5759fd3b54d07d75cb4"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_eleutherodactylusolivaceus/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 330950
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_eleutherodactylusolivaceus/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 32185
      sha256: "cdf558ce9807bb1a83815dd76fa26b7e2306ddf85bd2ca66dba276e4e39f000e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eleutherodactylusolivaceus/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eleutherodactylusolivaceus/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eleutherodactylusolivaceus/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-71.341661, -18.091664, -63.541661, -11.808331]
---

# eleutherodactylusolivaceus

Capa vectorial geonode:eleutherodactylusolivaceus de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:eleutherodactylusolivaceus`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_eleutherodactylusolivaceus`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_eleutherodactylusolivaceus)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 288
- **Extensión WGS84:** `[-71.341661, -18.091664, -63.541661, -11.808331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eleutherodactylusolivaceus/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_eleutherodactylusolivaceus) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_eleutherodactylusolivaceus`).
[^metadata]: Metadatos de geonode:eleutherodactylusolivaceus en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eleutherodactylusolivaceus/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eleutherodactylusolivaceus/datapackage.json`).
