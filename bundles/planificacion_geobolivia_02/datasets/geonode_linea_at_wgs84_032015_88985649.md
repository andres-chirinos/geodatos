---
type: "Dataset"
title: "Red eléctrica de alta tensión en Bolivia (2015)"
description: "Información geoesapcial de la red eléctrica de alta tensión para el suministro de energía en Bolivia, representado en tres categorías de distinto color rojo 69, azul 115 y verde 230 en KV . Elaborado por la Autoridad de fiscalización y control de electricidad (AE) con datos actualizados a marzo del…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_linea_at_wgs84_032015_88985649"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_linea_at_wgs84_032015_88985649)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_linea_at_wgs84_032015_88985649/metadata.json"
    title: "Metadatos de geonode:linea_at_wgs84_032015_88985649 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_linea_at_wgs84_032015_88985649/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red eléctrica de alta tensión en Bolivia (2015)"
    alt_label:
      - "geonode:linea_at_wgs84_032015_88985649"
      - "geodatosbolivia_planificacion_geobolivia_geonode_linea_at_wgs84_032015_88985649"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_linea_at_wgs84_032015_88985649/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 188170
      sha256: "1902d8b8ee30eda57b3894e2898c4ab44a97a2317958cf42297fb269b6859e3e"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_linea_at_wgs84_032015_88985649/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 506303
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_linea_at_wgs84_032015_88985649/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 77707
      sha256: "9fad708a1d5c01ae7c9a6a1369171aa08951735684a67498d9619d71b067dcf2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_linea_at_wgs84_032015_88985649/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_linea_at_wgs84_032015_88985649/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_linea_at_wgs84_032015_88985649/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.041588, -22.067461, -62.715684, -14.823186]
---

# Red eléctrica de alta tensión en Bolivia (2015)

Información geoesapcial de la red eléctrica de alta tensión para el suministro de energía en Bolivia, representado en tres categorías de distinto color rojo 69, azul 115 y verde 230 en KV . Elaborado por la Autoridad de fiscalización y control de electricidad (AE) con datos actualizados a marzo del año 2015 a escala 1:4500000.

## Ficha técnica

- **Capa original:** `geonode:linea_at_wgs84_032015_88985649`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_linea_at_wgs84_032015_88985649`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_linea_at_wgs84_032015_88985649)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 187
- **Extensión WGS84:** `[-69.041588, -22.067461, -62.715684, -14.823186]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_linea_at_wgs84_032015_88985649/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_linea_at_wgs84_032015_88985649) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_linea_at_wgs84_032015_88985649`).
[^metadata]: Metadatos de geonode:linea_at_wgs84_032015_88985649 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_linea_at_wgs84_032015_88985649/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_linea_at_wgs84_032015_88985649/datapackage.json`).
