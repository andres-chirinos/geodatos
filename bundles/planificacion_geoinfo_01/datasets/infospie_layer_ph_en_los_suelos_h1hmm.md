---
type: "Dataset"
title: "PH en los suelos"
description: "El mapa presenta el pH (potencial de hidrógeno) el cual indica el nivel de alcalinidad o acidez de distintas sustancias, en las diferentes regiones que contienen una concentración de hidrógeno en el territorio nacional."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_ph_en_los_suelos_h1hmm"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_ph_en_los_suelos_h1hmm)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_ph_en_los_suelos_h1hmm/metadata.json"
    title: "Metadatos de infospie:layer_ph_en_los_suelos_h1hmm en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_ph_en_los_suelos_h1hmm/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "PH en los suelos"
    alt_label:
      - "infospie:layer_ph_en_los_suelos_h1hmm"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_ph_en_los_suelos_h1hmm"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_ph_en_los_suelos_h1hmm/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 16664882
      sha256: "628a3e7be5639f2ffccf87fa8c4026501f525ec3fb95a6c0e60ec9ff4800612f"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_ph_en_los_suelos_h1hmm/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 69910263
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_ph_en_los_suelos_h1hmm/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 7849299
      sha256: "b2f300174191fd1246d221ca7bf608aa20f0f8d9ed11d83fa3c7c2990afc5a99"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_ph_en_los_suelos_h1hmm/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_ph_en_los_suelos_h1hmm/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_ph_en_los_suelos_h1hmm/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644337, -22.8917, -57.454434, -9.6735]
---

# PH en los suelos

El mapa presenta el pH (potencial de hidrógeno) el cual indica el nivel de alcalinidad o acidez de distintas sustancias, en las  diferentes regiones que contienen una concentración de hidrógeno en el territorio nacional.

## Ficha técnica

- **Capa original:** `infospie:layer_ph_en_los_suelos_h1hmm`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_ph_en_los_suelos_h1hmm`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_ph_en_los_suelos_h1hmm)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5603
- **Extensión WGS84:** `[-69.644337, -22.8917, -57.454434, -9.6735]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_ph_en_los_suelos_h1hmm/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_ph_en_los_suelos_h1hmm) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_ph_en_los_suelos_h1hmm`).
[^metadata]: Metadatos de infospie:layer_ph_en_los_suelos_h1hmm en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_ph_en_los_suelos_h1hmm/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_ph_en_los_suelos_h1hmm/datapackage.json`).
