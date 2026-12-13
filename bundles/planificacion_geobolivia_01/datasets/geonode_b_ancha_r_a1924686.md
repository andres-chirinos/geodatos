---
type: "Dataset"
title: "B ancha r"
description: "Capa geográfica publicada en el catálogo local de GeoBolivia."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_b_ancha_r_a1924686"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_b_ancha_r_a1924686)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_b_ancha_r_a1924686/metadata.json"
    title: "Metadatos de geonode:b_ancha_r_a1924686 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_b_ancha_r_a1924686/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "B ancha r"
    alt_label:
      - "geonode:b_ancha_r_a1924686"
      - "geodatosbolivia_planificacion_geobolivia_geonode_b_ancha_r_a1924686"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_b_ancha_r_a1924686/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 21753
      sha256: "fa1f357a61b34edcc8859b5cb973625b9f8e07278a58b8dcdfcbd56c8ead0ad1"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_b_ancha_r_a1924686/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 120832
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_b_ancha_r_a1924686/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 30581
      sha256: "50d70a77e2751d4d18c5a403650195b4dfba5d09355d2d61935c5d3e64c6b42b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_b_ancha_r_a1924686/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_b_ancha_r_a1924686/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_b_ancha_r_a1924686/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.44, -22.67, -57.71, -10.54]
---

# B ancha r

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:b_ancha_r_a1924686`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_b_ancha_r_a1924686`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_b_ancha_r_a1924686)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 316
- **Extensión WGS84:** `[-69.44, -22.67, -57.71, -10.54]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_b_ancha_r_a1924686/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_b_ancha_r_a1924686) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_b_ancha_r_a1924686`).
[^metadata]: Metadatos de geonode:b_ancha_r_a1924686 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_b_ancha_r_a1924686/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_b_ancha_r_a1924686/datapackage.json`).
