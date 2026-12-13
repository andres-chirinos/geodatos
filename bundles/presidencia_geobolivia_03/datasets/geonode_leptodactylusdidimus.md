---
type: "Dataset"
title: "leptodactylusdidimus"
description: "Capa vectorial geonode:leptodactylusdidimus de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_leptodactylusdidimus"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_leptodactylusdidimus)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_leptodactylusdidimus/metadata.json"
    title: "Metadatos de geonode:leptodactylusdidimus en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_leptodactylusdidimus/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "leptodactylusdidimus"
    alt_label:
      - "geonode:leptodactylusdidimus"
      - "geodatosbolivia_presidencia_geobolivia_geonode_leptodactylusdidimus"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_leptodactylusdidimus/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 17288
      sha256: "68063c0141aa7c8f1c4b87d2fbe9d1bd0d5c945b2ce0d1727212f8e374b759ff"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_leptodactylusdidimus/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 304368
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_leptodactylusdidimus/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26509
      sha256: "7f0aef9e50207d6ba97487a815a6641e1f67f6121b4e0dc65d030c4559a48fb1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_leptodactylusdidimus/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_leptodactylusdidimus/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_leptodactylusdidimus/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-73.358328, -18.441665, -62.549994, -10.516664]
---

# leptodactylusdidimus

Capa vectorial geonode:leptodactylusdidimus de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:leptodactylusdidimus`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_leptodactylusdidimus`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_leptodactylusdidimus)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-73.358328, -18.441665, -62.549994, -10.516664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_leptodactylusdidimus/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_leptodactylusdidimus) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_leptodactylusdidimus`).
[^metadata]: Metadatos de geonode:leptodactylusdidimus en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_leptodactylusdidimus/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_leptodactylusdidimus/datapackage.json`).
