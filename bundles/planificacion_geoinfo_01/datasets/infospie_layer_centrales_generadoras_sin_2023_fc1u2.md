---
type: "Dataset"
title: "Centrales Generadoras SIN 2023"
description: "Centrales Generadoras que inyectan al Sistema Interconectado Nacional SIN para el 10 de agosto de 2023 en Bolivia. Elaborado por el Viceministerio de Electricidad y Energías Renovables. Centrales Hidroeléctricas, Termoeléctricas (Turbo Gas y Diesel Oil), Eólicas, Biomasa y Solar. De acuerdo a repor…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_centrales_generadoras_sin_2023_fc1u2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_centrales_generadoras_sin_2023_fc1u2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centrales_generadoras_sin_2023_fc1u2/metadata.json"
    title: "Metadatos de infospie:layer_centrales_generadoras_sin_2023_fc1u2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centrales_generadoras_sin_2023_fc1u2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Centrales Generadoras SIN 2023"
    alt_label:
      - "infospie:layer_centrales_generadoras_sin_2023_fc1u2"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_centrales_generadoras_sin_2023_fc1u2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_centrales_generadoras_sin_2023_fc1u2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7182
      sha256: "cf186a5ee35305a416229b8b881014df6ae04a887299bf4b9fbb74e2b70b361c"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_centrales_generadoras_sin_2023_fc1u2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 18335
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_centrales_generadoras_sin_2023_fc1u2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24491
      sha256: "c163296ea2fb20c082b6ea3109acc9720c50a64ea26de93fa690a407f13fd6a8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centrales_generadoras_sin_2023_fc1u2/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centrales_generadoras_sin_2023_fc1u2/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centrales_generadoras_sin_2023_fc1u2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.181144, -21.835192, -62.838045, -14.340558]
---

# Centrales Generadoras SIN 2023

Centrales Generadoras que inyectan al Sistema Interconectado Nacional SIN para el 10 de agosto de  2023 en Bolivia. Elaborado por el Viceministerio de Electricidad y Energías Renovables. Centrales Hidroeléctricas, Termoeléctricas (Turbo Gas y Diesel Oil), Eólicas, Biomasa y Solar. De acuerdo a reporte y codificación del Comité Nacional de Despacho de Carga CNDC.

## Ficha técnica

- **Capa original:** `infospie:layer_centrales_generadoras_sin_2023_fc1u2`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_centrales_generadoras_sin_2023_fc1u2`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_centrales_generadoras_sin_2023_fc1u2)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 50
- **Extensión WGS84:** `[-68.181144, -21.835192, -62.838045, -14.340558]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centrales_generadoras_sin_2023_fc1u2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_centrales_generadoras_sin_2023_fc1u2) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_centrales_generadoras_sin_2023_fc1u2`).
[^metadata]: Metadatos de infospie:layer_centrales_generadoras_sin_2023_fc1u2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centrales_generadoras_sin_2023_fc1u2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centrales_generadoras_sin_2023_fc1u2/datapackage.json`).
