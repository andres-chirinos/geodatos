---
type: "Dataset"
title: "Ecorregiones"
description: "El mapa presenta la descripción general de ecorregiones en el territorio nacional."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_ecorregiones_lh85"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_ecorregiones_lh85)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_ecorregiones_lh85/metadata.json"
    title: "Metadatos de infospie:layer_ecorregiones_lh85 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_ecorregiones_lh85/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ecorregiones"
    alt_label:
      - "infospie:layer_ecorregiones_lh85"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_ecorregiones_lh85"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_ecorregiones_lh85/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7846776
      sha256: "77fbfb647b97340e1ea9203a9008ce54ae0cad5c7f7535e6281529ff027abe6a"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_ecorregiones_lh85/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 27455541
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_ecorregiones_lh85/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2163195
      sha256: "7fc7b92c9bfe422f2f8387406735a7a3770a7d50404538252ae074d3508161da"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_ecorregiones_lh85/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_ecorregiones_lh85/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_ecorregiones_lh85/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.651537, -22.905781, -57.454202, -9.656503]
---

# Ecorregiones

El mapa presenta la descripción general de ecorregiones en el territorio nacional.

## Ficha técnica

- **Capa original:** `infospie:layer_ecorregiones_lh85`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_ecorregiones_lh85`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_ecorregiones_lh85)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 676
- **Extensión WGS84:** `[-69.651537, -22.905781, -57.454202, -9.656503]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_ecorregiones_lh85/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_ecorregiones_lh85) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_ecorregiones_lh85`).
[^metadata]: Metadatos de infospie:layer_ecorregiones_lh85 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_ecorregiones_lh85/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_ecorregiones_lh85/datapackage.json`).
