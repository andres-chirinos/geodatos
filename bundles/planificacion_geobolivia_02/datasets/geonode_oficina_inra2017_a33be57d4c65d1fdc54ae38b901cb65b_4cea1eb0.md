---
type: "Dataset"
title: "Ubicación de oficinas del INRA a nivel Nacional (2017)"
description: "Oficinas del Instituto Nacional de Reforma Agraria - INRA a nivel nacional para acceso al público en general."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_oficina_inra2017_a33be57d4c65d1fdc54ae_f90bd6551724"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_oficina_inra2017_a33be57d4c65d1fdc54ae_f90bd6551724)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficina_inra2017_a33be57d4c65d1fdc54ae38b901cb65b_4cea1eb0/metadata.json"
    title: "Metadatos de geonode:oficina_inra2017_a33be57d4c65d1fdc54ae38b901cb65b_4cea1eb0 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficina_inra2017_a33be57d4c65d1fdc54ae38b901cb65b_4cea1eb0/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ubicación de oficinas del INRA a nivel Nacional (2017)"
    alt_label:
      - "geonode:oficina_inra2017_a33be57d4c65d1fdc54ae38b901cb65b_4cea1eb0"
      - "geodatosbolivia_planificacion_geobolivia_geonode_oficina_inra2017_a33be57d4c65d1fdc54ae_f90bd6551724"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_oficina_inra2017_a33be57d4c65d1fdc54ae_f90bd6551724/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4747
      sha256: "0b6e3f5ccc4ec27057299cd82410d5afea4e49f552abd01ac4914b59d434ba32"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_oficina_inra2017_a33be57d4c65d1fdc54ae_f90bd6551724/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5224
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_oficina_inra2017_a33be57d4c65d1fdc54ae_f90bd6551724/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19837
      sha256: "99dc672e2896df73e8fb36a3979a7a069d57a72dbb8cb4001d8907330af3b8bb"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficina_inra2017_a33be57d4c65d1fdc54ae38b901cb65b_4cea1eb0/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficina_inra2017_a33be57d4c65d1fdc54ae38b901cb65b_4cea1eb0/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficina_inra2017_a33be57d4c65d1fdc54ae38b901cb65b_4cea1eb0/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.7635, -21.536, -63.1694, -11.024]
---

# Ubicación de oficinas del INRA a nivel Nacional (2017)

Oficinas del Instituto Nacional de Reforma Agraria - INRA a nivel nacional para acceso al público en general.

## Ficha técnica

- **Capa original:** `geonode:oficina_inra2017_a33be57d4c65d1fdc54ae38b901cb65b_4cea1eb0`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_oficina_inra2017_a33be57d4c65d1fdc54ae_f90bd6551724`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_oficina_inra2017_a33be57d4c65d1fdc54ae_f90bd6551724)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 12
- **Extensión WGS84:** `[-68.7635, -21.536, -63.1694, -11.024]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficina_inra2017_a33be57d4c65d1fdc54ae38b901cb65b_4cea1eb0/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_oficina_inra2017_a33be57d4c65d1fdc54ae_f90bd6551724) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_oficina_inra2017_a33be57d4c65d1fdc54ae_f90bd6551724`).
[^metadata]: Metadatos de geonode:oficina_inra2017_a33be57d4c65d1fdc54ae38b901cb65b_4cea1eb0 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficina_inra2017_a33be57d4c65d1fdc54ae38b901cb65b_4cea1eb0/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficina_inra2017_a33be57d4c65d1fdc54ae38b901cb65b_4cea1eb0/datapackage.json`).
