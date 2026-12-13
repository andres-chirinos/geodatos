---
type: "Dataset"
title: "Monitoreo de Focos de Calor en Bolivia - ABT_ 2016"
description: "El mapa muestra los puntos de focos de calor identificados hasta el mes de septiembre del 2016. La identificación de los focos de calor, deriva del fundamento teórico – científico del INPE (Setzer et. al., 2006; Setzer, et al., 2013) y de la NASA (Giglio L, 2013; Giglio L, 2015), este es complement…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_f_calor092016"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_f_calor092016)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_f_calor092016/metadata.json"
    title: "Metadatos de geonode:f_calor092016 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_f_calor092016/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Monitoreo de Focos de Calor en Bolivia - ABT_ 2016"
    alt_label:
      - "geonode:f_calor092016"
      - "geodatosbolivia_presidencia_geobolivia_geonode_f_calor092016"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_f_calor092016/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10838226
      sha256: "989f4c805aaeb9bcf48eda318c57c2f9a53e3e61916ba1076b387c60ccbf4327"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_f_calor092016/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 237230218
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_f_calor092016/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 7158634
      sha256: "6afeeb0a2ece434c9e2d8cd62bee1e752d0016b8fa72efa606f65876e82b50f5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_f_calor092016/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_f_calor092016/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_f_calor092016/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.56493, -22.858, -57.567, -9.698]
---

# Monitoreo de Focos de Calor en Bolivia - ABT_ 2016

El mapa muestra los puntos de focos de calor identificados hasta el mes de septiembre del 2016. La identificación de los focos de calor, deriva del fundamento teórico – científico del INPE (Setzer et. al., 2006; Setzer, et al., 2013) y de la NASA (Giglio L, 2013; Giglio L, 2015), este es complementado con herramientas de geo-procesamiento desarrolladas en la UMIG. Elaborado por la Autoridad de Fiscalización y Control Social de Bosques y Tierra (ABT).

## Ficha técnica

- **Capa original:** `geonode:f_calor092016`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_f_calor092016`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_f_calor092016)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 465317
- **Extensión WGS84:** `[-69.56493, -22.858, -57.567, -9.698]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_f_calor092016/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_f_calor092016) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_f_calor092016`).
[^metadata]: Metadatos de geonode:f_calor092016 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_f_calor092016/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_f_calor092016/datapackage.json`).
