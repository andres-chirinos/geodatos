---
type: "Dataset"
title: "Localización de recintos penitenciarios a nivel nacional, 2017"
description: "El mapa localiza geograficamente los recintos carcelarios o penitenciarios que se hallan en el territorio nacional, datos actualizados a marzo del 2017."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_penitenciario"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_penitenciario)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_penitenciario/metadata.json"
    title: "Metadatos de geonode:penitenciario en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_penitenciario/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de recintos penitenciarios a nivel nacional, 2017"
    alt_label:
      - "geonode:penitenciario"
      - "geodatosbolivia_presidencia_geobolivia_geonode_penitenciario"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_penitenciario/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8847
      sha256: "45f113351775bc3be6facd9eec087b1f53029f3ab426f90a45d5d6a0164cad7b"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_penitenciario/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 21721
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_penitenciario/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 27628
      sha256: "0bf400b7f6e13f0ccdc867993f147ec8fbfa41afa2453c978d8836aae67576ed"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_penitenciario/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_penitenciario/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_penitenciario/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.247706, -22.727859, -57.810574, -10.824075]
---

# Localización de recintos penitenciarios a nivel nacional, 2017

El mapa localiza geograficamente los recintos carcelarios o penitenciarios que se hallan en el territorio nacional, datos actualizados a marzo del 2017.

## Ficha técnica

- **Capa original:** `geonode:penitenciario`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_penitenciario`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_penitenciario)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 62
- **Extensión WGS84:** `[-69.247706, -22.727859, -57.810574, -10.824075]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_penitenciario/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_penitenciario) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_penitenciario`).
[^metadata]: Metadatos de geonode:penitenciario en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_penitenciario/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_penitenciario/datapackage.json`).
