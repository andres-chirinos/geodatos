---
type: "Dataset"
title: "eubuccoversicolor"
description: "Capa vectorial geonode:eubuccoversicolor de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_eubuccoversicolor"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_eubuccoversicolor)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eubuccoversicolor/metadata.json"
    title: "Metadatos de geonode:eubuccoversicolor en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eubuccoversicolor/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "eubuccoversicolor"
    alt_label:
      - "geonode:eubuccoversicolor"
      - "geodatosbolivia_presidencia_geobolivia_geonode_eubuccoversicolor"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_eubuccoversicolor/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 172971
      sha256: "66864edd23bfc3b16724e0e997aa63aea5a53925228b477ea9ba53df594a016a"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_eubuccoversicolor/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4614888
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_eubuccoversicolor/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 189632
      sha256: "294ffc7fc4489bd543a3c99b0df33ee4a8b553c99b65a8d0a3ba8d1c6b6c816c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eubuccoversicolor/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eubuccoversicolor/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eubuccoversicolor/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-78.699995, -18.141664, -63.383327, -5.124997]
---

# eubuccoversicolor

Capa vectorial geonode:eubuccoversicolor de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:eubuccoversicolor`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_eubuccoversicolor`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_eubuccoversicolor)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3856
- **Extensión WGS84:** `[-78.699995, -18.141664, -63.383327, -5.124997]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eubuccoversicolor/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_eubuccoversicolor) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_eubuccoversicolor`).
[^metadata]: Metadatos de geonode:eubuccoversicolor en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eubuccoversicolor/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eubuccoversicolor/datapackage.json`).
