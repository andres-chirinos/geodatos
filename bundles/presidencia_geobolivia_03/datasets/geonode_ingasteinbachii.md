---
type: "Dataset"
title: "ingasteinbachii"
description: "Capa vectorial geonode:ingasteinbachii de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ingasteinbachii"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ingasteinbachii)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingasteinbachii/metadata.json"
    title: "Metadatos de geonode:ingasteinbachii en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingasteinbachii/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "ingasteinbachii"
    alt_label:
      - "geonode:ingasteinbachii"
      - "geodatosbolivia_presidencia_geobolivia_geonode_ingasteinbachii"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ingasteinbachii/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 62223
      sha256: "be05e62bcb20d30dd30b001e1b8eaea63c11944ba8c37d8194644d466d6d132f"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ingasteinbachii/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1621356
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ingasteinbachii/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 76972
      sha256: "8478fc1c14f3b74c15328c65c47b73d750df71289a25bdc8e544be925975f98b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingasteinbachii/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingasteinbachii/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingasteinbachii/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-72.308328, -18.166664, -62.683327, -9.499997]
---

# ingasteinbachii

Capa vectorial geonode:ingasteinbachii de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:ingasteinbachii`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_ingasteinbachii`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ingasteinbachii)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1608
- **Extensión WGS84:** `[-72.308328, -18.166664, -62.683327, -9.499997]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingasteinbachii/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ingasteinbachii) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ingasteinbachii`).
[^metadata]: Metadatos de geonode:ingasteinbachii en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingasteinbachii/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingasteinbachii/datapackage.json`).
