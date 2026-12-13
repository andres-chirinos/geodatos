---
type: "Dataset"
title: "Red eléctrica de alta tensión en Bolivia (2018)"
description: "Información geográfica de la distribución espacial de la red eléctrica de alta tensión para el suministro de energía en Bolivia a escala 1:4.500.000, representado en tres categorías de distinto color rojo 69, azul 115 y verde 230 en KV . Elaborado por la Autoridad de Fiscalización y Control Social…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lineas_at_2018_e61f5bf8"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lineas_at_2018_e61f5bf8)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineas_at_2018_e61f5bf8/metadata.json"
    title: "Metadatos de geonode:lineas_at_2018_e61f5bf8 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineas_at_2018_e61f5bf8/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red eléctrica de alta tensión en Bolivia (2018)"
    alt_label:
      - "geonode:lineas_at_2018_e61f5bf8"
      - "geodatosbolivia_planificacion_geobolivia_geonode_lineas_at_2018_e61f5bf8"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lineas_at_2018_e61f5bf8/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 278557
      sha256: "e40dde54b36db5edcea03a62cd3e782f1f9f7a672654ab52f73575fedce811fc"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lineas_at_2018_e61f5bf8/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 624856
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lineas_at_2018_e61f5bf8/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 86644
      sha256: "a37cde7e53cc262cede701c95b35e77087506e3a3ba42155e507a89c9de462ed"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineas_at_2018_e61f5bf8/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineas_at_2018_e61f5bf8/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineas_at_2018_e61f5bf8/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.041588, -22.067461, -62.64001, -14.339592]
---

# Red eléctrica de alta tensión en Bolivia (2018)

Información geográfica de la distribución espacial de la red eléctrica de alta tensión para el suministro de energía en Bolivia a escala 1:4.500.000, representado en tres categorías de distinto color rojo 69, azul 115 y verde 230 en KV . Elaborado por la Autoridad de Fiscalización y Control Social de Electricidad (AE) con datos actualizados a marzo del año 2018.

## Ficha técnica

- **Capa original:** `geonode:lineas_at_2018_e61f5bf8`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_lineas_at_2018_e61f5bf8`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lineas_at_2018_e61f5bf8)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 233
- **Extensión WGS84:** `[-69.041588, -22.067461, -62.64001, -14.339592]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineas_at_2018_e61f5bf8/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lineas_at_2018_e61f5bf8) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lineas_at_2018_e61f5bf8`).
[^metadata]: Metadatos de geonode:lineas_at_2018_e61f5bf8 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineas_at_2018_e61f5bf8/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineas_at_2018_e61f5bf8/datapackage.json`).
