---
type: "Dataset"
title: "Ubicación de oficinas del INRA a nivel Nacional 2017"
description: "Oficinas del Instituto Nacional de Reforma Agraria - INRA a nivela nacional para acceso al público en general."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_oficina_inra2017_a33be57d4c65d1fdc54ae38b901cb65b"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_oficina_inra2017_a33be57d4c65d1fdc54ae38b901cb65b)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficina_inra2017_a33be57d4c65d1fdc54ae38b901cb65b/metadata.json"
    title: "Metadatos de geonode:oficina_inra2017_a33be57d4c65d1fdc54ae38b901cb65b en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficina_inra2017_a33be57d4c65d1fdc54ae38b901cb65b/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ubicación de oficinas del INRA a nivel Nacional 2017"
    alt_label:
      - "geonode:oficina_inra2017_a33be57d4c65d1fdc54ae38b901cb65b"
      - "geodatosbolivia_presidencia_geobolivia_geonode_oficina_inra2017_a33be57d4c65d1fdc54ae38b901cb65b"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_oficina_inra2017_a33be57d4c65d1fdc54ae38b901cb65b/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4669
      sha256: "879fea5f99be09bd271e6b04a3d7797f6fc0c4b37279258ecd95ffb777ca621b"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_oficina_inra2017_a33be57d4c65d1fdc54ae38b901cb65b/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5065
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_oficina_inra2017_a33be57d4c65d1fdc54ae38b901cb65b/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19837
      sha256: "99dc672e2896df73e8fb36a3979a7a069d57a72dbb8cb4001d8907330af3b8bb"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficina_inra2017_a33be57d4c65d1fdc54ae38b901cb65b/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficina_inra2017_a33be57d4c65d1fdc54ae38b901cb65b/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficina_inra2017_a33be57d4c65d1fdc54ae38b901cb65b/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.7635, -21.536, -63.1694, -11.024]
---

# Ubicación de oficinas del INRA a nivel Nacional 2017

Oficinas del Instituto Nacional de Reforma Agraria - INRA a nivela nacional para acceso al público en general.

## Ficha técnica

- **Capa original:** `geonode:oficina_inra2017_a33be57d4c65d1fdc54ae38b901cb65b`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_oficina_inra2017_a33be57d4c65d1fdc54ae38b901cb65b`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_oficina_inra2017_a33be57d4c65d1fdc54ae38b901cb65b)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 12
- **Extensión WGS84:** `[-68.7635, -21.536, -63.1694, -11.024]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficina_inra2017_a33be57d4c65d1fdc54ae38b901cb65b/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_oficina_inra2017_a33be57d4c65d1fdc54ae38b901cb65b) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_oficina_inra2017_a33be57d4c65d1fdc54ae38b901cb65b`).
[^metadata]: Metadatos de geonode:oficina_inra2017_a33be57d4c65d1fdc54ae38b901cb65b en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficina_inra2017_a33be57d4c65d1fdc54ae38b901cb65b/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficina_inra2017_a33be57d4c65d1fdc54ae38b901cb65b/datapackage.json`).
