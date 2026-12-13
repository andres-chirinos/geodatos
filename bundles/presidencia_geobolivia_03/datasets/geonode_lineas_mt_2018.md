---
type: "Dataset"
title: "Red eléctrica de media tensión en Bolivia_ 2018"
description: "Este mapa representa la distribución espacial de la red eléctrica de media tensión para el suministro de energía en Bolivia, a escala 1:4.500.000. Elaborado por la Autoridad de Fiscalización y Control Social de Electricidad (AE) con datos actualizados a marzo de 2018."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lineas_mt_2018"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lineas_mt_2018)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_mt_2018/metadata.json"
    title: "Metadatos de geonode:lineas_mt_2018 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_mt_2018/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red eléctrica de media tensión en Bolivia_ 2018"
    alt_label:
      - "geonode:lineas_mt_2018"
      - "geodatosbolivia_presidencia_geobolivia_geonode_lineas_mt_2018"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lineas_mt_2018/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 17340931
      sha256: "a766db20ef4f27954e018f8353a779eaafc759c75b9aadebea1740b1715576e1"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lineas_mt_2018/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 120287785
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lineas_mt_2018/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 4200229
      sha256: "ee91af89b3541b7309519a4caac238b34d6edfa90bcb7a2c52b2fb1339ef0b47"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_mt_2018/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_mt_2018/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_mt_2018/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.535837, -22.256188, -57.700456, -10.924776]
---

# Red eléctrica de media tensión en Bolivia_ 2018

Este mapa representa la distribución espacial de la red eléctrica de media tensión para el suministro de energía en Bolivia, a escala 1:4.500.000. Elaborado por la Autoridad de Fiscalización y Control Social de Electricidad (AE) con datos actualizados a marzo de 2018.

## Ficha técnica

- **Capa original:** `geonode:lineas_mt_2018`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_lineas_mt_2018`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lineas_mt_2018)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 290193
- **Extensión WGS84:** `[-69.535837, -22.256188, -57.700456, -10.924776]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_mt_2018/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lineas_mt_2018) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lineas_mt_2018`).
[^metadata]: Metadatos de geonode:lineas_mt_2018 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_mt_2018/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_mt_2018/datapackage.json`).
