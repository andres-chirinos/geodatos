---
type: "Dataset"
title: "Red eléctrica de alta tensión en Bolivia (2012)"
description: "Información geoespacial de la distribución espacial de la red eléctrica de alta tensión para el suministro de energía en Bolivia, representado en tres categorías de distinto color rojo 69, azul 115 y verde 230 en KV . Elaborado por la Autoridad de fiscalización y control de electricidad (AE) con da…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_linea_alta_tension_59aa6214"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_linea_alta_tension_59aa6214)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_linea_alta_tension_59aa6214/metadata.json"
    title: "Metadatos de geonode:linea_alta_tension_59aa6214 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_linea_alta_tension_59aa6214/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red eléctrica de alta tensión en Bolivia (2012)"
    alt_label:
      - "geonode:linea_alta_tension_59aa6214"
      - "geodatosbolivia_planificacion_geobolivia_geonode_linea_alta_tension_59aa6214"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_linea_alta_tension_59aa6214/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 114740
      sha256: "c1dade305149262e78dcb3794efbf3741c57d9afc327f66418eaea69e240b33c"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_linea_alta_tension_59aa6214/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 357895
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_linea_alta_tension_59aa6214/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 54116
      sha256: "adb2088698ba1a5a426e916cc9955da512e19556fd45ec7d7372b92854ee4a98"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_linea_alta_tension_59aa6214/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_linea_alta_tension_59aa6214/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_linea_alta_tension_59aa6214/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.041588, -22.067601, -62.717896, -14.826682]
---

# Red eléctrica de alta tensión en Bolivia (2012)

Información geoespacial de la distribución espacial de la red eléctrica de alta tensión para el suministro de energía en Bolivia, representado en tres categorías de distinto color rojo 69, azul 115 y verde 230 en KV . Elaborado por la Autoridad de fiscalización y control de electricidad (AE) con datos actualizados a diciembre del año 2012 a escala 1:4500000.

## Ficha técnica

- **Capa original:** `geonode:linea_alta_tension_59aa6214`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_linea_alta_tension_59aa6214`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_linea_alta_tension_59aa6214)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 118
- **Extensión WGS84:** `[-69.041588, -22.067601, -62.717896, -14.826682]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_linea_alta_tension_59aa6214/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_linea_alta_tension_59aa6214) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_linea_alta_tension_59aa6214`).
[^metadata]: Metadatos de geonode:linea_alta_tension_59aa6214 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_linea_alta_tension_59aa6214/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_linea_alta_tension_59aa6214/datapackage.json`).
