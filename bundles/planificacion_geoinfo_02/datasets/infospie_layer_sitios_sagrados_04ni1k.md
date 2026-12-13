---
type: "Dataset"
title: "Sitios Sagrados"
description: "El mapa presenta la ubicación de los sitios sagrados en territorio nacional."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geoinfo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_sitios_sagrados_04ni1k"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_sitios_sagrados_04ni1k)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sitios_sagrados_04ni1k/metadata.json"
    title: "Metadatos de infospie:layer_sitios_sagrados_04ni1k en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sitios_sagrados_04ni1k/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Sitios Sagrados"
    alt_label:
      - "infospie:layer_sitios_sagrados_04ni1k"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_sitios_sagrados_04ni1k"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_sitios_sagrados_04ni1k/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10130
      sha256: "d85b851ed00c9d569f15f417ff44d2a04fb3d0bddd7a883c464d4977da5fca61"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_sitios_sagrados_04ni1k/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 28925
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_sitios_sagrados_04ni1k/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25049
      sha256: "2a845ca2c0ff47496e0f9b988d15d2afb4aa3bf80698c9f3db0952a6caf559e6"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geoinfo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sitios_sagrados_04ni1k/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sitios_sagrados_04ni1k/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sitios_sagrados_04ni1k/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.444179, -22.208272, -58.167942, -10.266713]
---

# Sitios Sagrados

El mapa presenta la ubicación de los sitios sagrados en territorio nacional.

## Ficha técnica

- **Capa original:** `infospie:layer_sitios_sagrados_04ni1k`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_sitios_sagrados_04ni1k`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_sitios_sagrados_04ni1k)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 119
- **Extensión WGS84:** `[-69.444179, -22.208272, -58.167942, -10.266713]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sitios_sagrados_04ni1k/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_sitios_sagrados_04ni1k) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_sitios_sagrados_04ni1k`).
[^metadata]: Metadatos de infospie:layer_sitios_sagrados_04ni1k en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sitios_sagrados_04ni1k/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sitios_sagrados_04ni1k/datapackage.json`).
