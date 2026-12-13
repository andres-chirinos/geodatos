---
type: "Dataset"
title: "Índice de Vulnerabilidad al Cambio Climático"
description: "El mapa muestra la cobertura de vulnerabilidad ante el cambio climático a nivel municipal en Bolivia, elaborada por la APMT, identificando municipios clasificados en niveles de vulnerabilidad de muy alta a baja frente a fenómenos climáticos y ambientales, como apoyo para la planificación territoria…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_vulnerabilidad_al_cambio_76d22e3d7c1e"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_vulnerabilidad_al_cambio_76d22e3d7c1e)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_vulnerabilidad_al_cambio_climatico_lnglc/metadata.json"
    title: "Metadatos de infospie:layer_indice_de_vulnerabilidad_al_cambio_climatico_lnglc en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_vulnerabilidad_al_cambio_climatico_lnglc/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Índice de Vulnerabilidad al Cambio Climático"
    alt_label:
      - "infospie:layer_indice_de_vulnerabilidad_al_cambio_climatico_lnglc"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_vulnerabilidad_al_cambio_76d22e3d7c1e"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_vulnerabilidad_al_cambio_76d22e3d7c1e/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6805349
      sha256: "f313678003c0288349773034184325270350a5187071cf874ebdaa996681e978"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_vulnerabilidad_al_cambio_76d22e3d7c1e/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 22016053
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_vulnerabilidad_al_cambio_76d22e3d7c1e/dataset.pmtiles"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_vulnerabilidad_al_cambio_climatico_lnglc/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_vulnerabilidad_al_cambio_climatico_lnglc/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_vulnerabilidad_al_cambio_climatico_lnglc/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Índice de Vulnerabilidad al Cambio Climático

El mapa muestra la cobertura de vulnerabilidad ante el cambio climático a nivel municipal en Bolivia, elaborada por la APMT, identificando municipios clasificados en niveles de vulnerabilidad de muy alta a baja frente a fenómenos climáticos y ambientales, como apoyo para la planificación territorial y la gestión de riesgos.

## Ficha técnica

- **Capa original:** `infospie:layer_indice_de_vulnerabilidad_al_cambio_climatico_lnglc`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_vulnerabilidad_al_cambio_76d22e3d7c1e`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_vulnerabilidad_al_cambio_76d22e3d7c1e)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 341
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_vulnerabilidad_al_cambio_climatico_lnglc/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_vulnerabilidad_al_cambio_76d22e3d7c1e) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_vulnerabilidad_al_cambio_76d22e3d7c1e`).
[^metadata]: Metadatos de infospie:layer_indice_de_vulnerabilidad_al_cambio_climatico_lnglc en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_vulnerabilidad_al_cambio_climatico_lnglc/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_vulnerabilidad_al_cambio_climatico_lnglc/datapackage.json`).
