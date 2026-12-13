---
type: "Dataset"
title: "Comunidades Pesqueras del Lago Titicaca"
description: "Representa las comunidades dedicadas a la actividad de pesca en el Lago Titicaca."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_bio_com_pesqueras_lt_56a4feab"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_bio_com_pesqueras_lt_56a4feab)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bio_com_pesqueras_lt_56a4feab/metadata.json"
    title: "Metadatos de geonode:bio_com_pesqueras_lt_56a4feab en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bio_com_pesqueras_lt_56a4feab/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Comunidades Pesqueras del Lago Titicaca"
    alt_label:
      - "geonode:bio_com_pesqueras_lt_56a4feab"
      - "geodatosbolivia_planificacion_geobolivia_geonode_bio_com_pesqueras_lt_56a4feab"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_bio_com_pesqueras_lt_56a4feab/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 19515
      sha256: "fbeaf6b92ed70147c342b6fbfbf5000c1a6dbc6a4202d7f7687c4e841df815f4"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_bio_com_pesqueras_lt_56a4feab/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 73565
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_bio_com_pesqueras_lt_56a4feab/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24747
      sha256: "999e5a87d0bcf9f278b803dd75067d7e0d8fee109833e25482aa8de999e9094b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bio_com_pesqueras_lt_56a4feab/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bio_com_pesqueras_lt_56a4feab/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bio_com_pesqueras_lt_56a4feab/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.806255, -16.59505, -68.569731, -15.130086]
---

# Comunidades Pesqueras del Lago Titicaca

Representa las comunidades dedicadas a la actividad de pesca en el Lago Titicaca.

## Ficha técnica

- **Capa original:** `geonode:bio_com_pesqueras_lt_56a4feab`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_bio_com_pesqueras_lt_56a4feab`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_bio_com_pesqueras_lt_56a4feab)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 210
- **Extensión WGS84:** `[-70.806255, -16.59505, -68.569731, -15.130086]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bio_com_pesqueras_lt_56a4feab/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_bio_com_pesqueras_lt_56a4feab) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_bio_com_pesqueras_lt_56a4feab`).
[^metadata]: Metadatos de geonode:bio_com_pesqueras_lt_56a4feab en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bio_com_pesqueras_lt_56a4feab/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bio_com_pesqueras_lt_56a4feab/datapackage.json`).
