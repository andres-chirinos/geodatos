---
type: "Dataset"
title: "municipio_fococalor14092020"
description: "Capa vectorial geonode:municipio_fococalor14092020 de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipio_fococalor14092020"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_municipio_fococalor14092020)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipio_fococalor14092020/metadata.json"
    title: "Metadatos de geonode:municipio_fococalor14092020 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipio_fococalor14092020/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "municipio_fococalor14092020"
    alt_label:
      - "geonode:municipio_fococalor14092020"
      - "geodatosbolivia_presidencia_geobolivia_geonode_municipio_fococalor14092020"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipio_fococalor14092020/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 695400
      sha256: "42f80755d317a01b0ff0cb3074cb65f6e964bdb88f8d803fb6b9a779d8b585d6"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipio_fococalor14092020/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1378065
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipio_fococalor14092020/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 76870
      sha256: "81f575b736ca0cae138a7b7adffeab8b4d4f6793c0704a927ae1d12c28cf07aa"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipio_fococalor14092020/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipio_fococalor14092020/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipio_fococalor14092020/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.515781, -18.41661, -57.636517, -11.966491]
---

# municipio_fococalor14092020

Capa vectorial geonode:municipio_fococalor14092020 de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:municipio_fococalor14092020`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_municipio_fococalor14092020`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipio_fococalor14092020)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 11
- **Extensión WGS84:** `[-66.515781, -18.41661, -57.636517, -11.966491]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipio_fococalor14092020/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_municipio_fococalor14092020) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipio_fococalor14092020`).
[^metadata]: Metadatos de geonode:municipio_fococalor14092020 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipio_fococalor14092020/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipio_fococalor14092020/datapackage.json`).
