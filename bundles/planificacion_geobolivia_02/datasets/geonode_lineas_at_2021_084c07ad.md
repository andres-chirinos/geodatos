---
type: "Dataset"
title: "Red eléctrica de alta tensión en Bolivia (2021)"
description: "Información geográfica de la distribución espacial de la red eléctrica de alta tensión para el suministro de energía en Bolivia a escala 1:4.500.000, representado en cinco categorías de distinto color: Amarillo 24,9, Rojo 69,Azul 115, Negro 132 y Verde 230 en kilo voltios (kV) . Elaborado por la Au…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lineas_at_2021_084c07ad"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lineas_at_2021_084c07ad)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineas_at_2021_084c07ad/metadata.json"
    title: "Metadatos de geonode:lineas_at_2021_084c07ad en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineas_at_2021_084c07ad/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red eléctrica de alta tensión en Bolivia (2021)"
    alt_label:
      - "geonode:lineas_at_2021_084c07ad"
      - "geodatosbolivia_planificacion_geobolivia_geonode_lineas_at_2021_084c07ad"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lineas_at_2021_084c07ad/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 347871
      sha256: "dfe4973271e3f8abc30fb9de177a9b466f4b125a103a3aae0b788d3790853c30"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lineas_at_2021_084c07ad/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 782531
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lineas_at_2021_084c07ad/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 110418
      sha256: "536e45838fff26cfa1610cb8dbee828949567db4fe6686130e1520fe0233574d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineas_at_2021_084c07ad/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineas_at_2021_084c07ad/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineas_at_2021_084c07ad/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.041588, -22.715139, -62.509036, -14.339592]
---

# Red eléctrica de alta tensión en Bolivia (2021)

Información geográfica de la distribución espacial de la red eléctrica de alta tensión para el suministro de energía en Bolivia a escala 1:4.500.000, representado en cinco categorías de distinto color: Amarillo 24,9, Rojo 69,Azul 115, Negro 132 y Verde 230 en kilo voltios (kV) . Elaborado por la Autoridad de Fiscalización de Electricidad y Tecnología Nuclear (AETN) con datos de la gestión 2021.

## Ficha técnica

- **Capa original:** `geonode:lineas_at_2021_084c07ad`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_lineas_at_2021_084c07ad`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lineas_at_2021_084c07ad)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 292
- **Extensión WGS84:** `[-69.041588, -22.715139, -62.509036, -14.339592]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineas_at_2021_084c07ad/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lineas_at_2021_084c07ad) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lineas_at_2021_084c07ad`).
[^metadata]: Metadatos de geonode:lineas_at_2021_084c07ad en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineas_at_2021_084c07ad/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineas_at_2021_084c07ad/datapackage.json`).
