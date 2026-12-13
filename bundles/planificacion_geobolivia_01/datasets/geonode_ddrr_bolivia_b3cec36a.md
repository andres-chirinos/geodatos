---
type: "Dataset"
title: "Localización de oficinas derechos reales (2017)"
description: "Información geoespacial de la ubicación de las oficinas de Derechos Reales a nivel nacional. Elaborado por el Consejo de la Magistratura, con datos actualizados a marzo de 2017."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ddrr_bolivia_b3cec36a"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_ddrr_bolivia_b3cec36a)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ddrr_bolivia_b3cec36a/metadata.json"
    title: "Metadatos de geonode:ddrr_bolivia_b3cec36a en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ddrr_bolivia_b3cec36a/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de oficinas derechos reales (2017)"
    alt_label:
      - "geonode:ddrr_bolivia_b3cec36a"
      - "geodatosbolivia_planificacion_geobolivia_geonode_ddrr_bolivia_b3cec36a"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ddrr_bolivia_b3cec36a/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8390
      sha256: "9ac480b10c14cacc303c4d8253ae4ab2d096784876da7b99158969d3ed6519e0"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ddrr_bolivia_b3cec36a/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 21409
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ddrr_bolivia_b3cec36a/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24698
      sha256: "1513a27a7155114ba14466e5699cd2a7df349b6e6284b39c43b1ad91123b58c7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ddrr_bolivia_b3cec36a/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ddrr_bolivia_b3cec36a/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ddrr_bolivia_b3cec36a/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.76, -22.736, -57.802, -10.996]
---

# Localización de oficinas derechos reales (2017)

Información geoespacial de la ubicación de las oficinas de Derechos Reales a nivel nacional. Elaborado por el Consejo de la Magistratura, con datos actualizados a marzo de 2017.

## Ficha técnica

- **Capa original:** `geonode:ddrr_bolivia_b3cec36a`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_ddrr_bolivia_b3cec36a`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ddrr_bolivia_b3cec36a)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 48
- **Extensión WGS84:** `[-68.76, -22.736, -57.802, -10.996]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ddrr_bolivia_b3cec36a/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_ddrr_bolivia_b3cec36a) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ddrr_bolivia_b3cec36a`).
[^metadata]: Metadatos de geonode:ddrr_bolivia_b3cec36a en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ddrr_bolivia_b3cec36a/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ddrr_bolivia_b3cec36a/datapackage.json`).
