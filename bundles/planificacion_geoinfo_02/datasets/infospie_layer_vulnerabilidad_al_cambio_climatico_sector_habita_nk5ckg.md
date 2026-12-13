---
type: "Dataset"
title: "Vulnerabilidad al Cambio Climático - Sector hábitat Humano"
description: "El mapa muestra la cobertura de vulnerabilidad al cambio climático del sector hábitat humano a nivel municipal en Bolivia, elaborada por la APMT, identificando municipios clasificados en niveles de vulnerabilidad de muy alta a baja según su exposición a amenazas, sensibilidad de la población y limi…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_al_cambio_climatico_829840267ec6"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_al_cambio_climatico_829840267ec6)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_al_cambio_climatico_sector_habita_nk5ckg/metadata.json"
    title: "Metadatos de infospie:layer_vulnerabilidad_al_cambio_climatico__sector_habita_nk5ckg en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_al_cambio_climatico_sector_habita_nk5ckg/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Vulnerabilidad al Cambio Climático - Sector hábitat Humano"
    alt_label:
      - "infospie:layer_vulnerabilidad_al_cambio_climatico__sector_habita_nk5ckg"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_al_cambio_climatico_829840267ec6"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_al_cambio_climatico_829840267ec6/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6805445
      sha256: "b2eedbe93b0c9bdc4b152d30dbd654aeb700b211df2984d9af76ce436ebc1252"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_al_cambio_climatico_829840267ec6/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 22018099
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_al_cambio_climatico_829840267ec6/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1329466
      sha256: "298a658c0e74631b26290d98c1eddf7ccf7547c9c0444589a88154b03636dd17"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_al_cambio_climatico_sector_habita_nk5ckg/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_al_cambio_climatico_sector_habita_nk5ckg/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_al_cambio_climatico_sector_habita_nk5ckg/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Vulnerabilidad al Cambio Climático - Sector hábitat Humano

El mapa muestra la cobertura de vulnerabilidad al cambio climático del sector hábitat humano a nivel municipal en Bolivia, elaborada por la APMT, identificando municipios clasificados en niveles de vulnerabilidad de muy alta a baja según su exposición a amenazas, sensibilidad de la población y limitaciones en infraestructura y servicios para la movilidad y desarrollo de actividades socioeconómicas.

## Ficha técnica

- **Capa original:** `infospie:layer_vulnerabilidad_al_cambio_climatico__sector_habita_nk5ckg`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_al_cambio_climatico_829840267ec6`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_al_cambio_climatico_829840267ec6)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 341
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_al_cambio_climatico_sector_habita_nk5ckg/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_al_cambio_climatico_829840267ec6) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_al_cambio_climatico_829840267ec6`).
[^metadata]: Metadatos de infospie:layer_vulnerabilidad_al_cambio_climatico__sector_habita_nk5ckg en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_al_cambio_climatico_sector_habita_nk5ckg/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_al_cambio_climatico_sector_habita_nk5ckg/datapackage.json`).
