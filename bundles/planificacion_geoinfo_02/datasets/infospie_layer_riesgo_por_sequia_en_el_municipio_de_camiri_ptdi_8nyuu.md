---
type: "Dataset"
title: "Riesgo por sequía en el municipio de Camiri - PTDI"
description: "El mapa describe el nivel de riesgo por sequía en el municipio de Camiri, según el PTDI 2021 - 2025."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_por_sequia_en_el_municipio_cf51474e2c4c"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_por_sequia_en_el_municipio_cf51474e2c4c)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_por_sequia_en_el_municipio_de_camiri_ptdi_8nyuu/metadata.json"
    title: "Metadatos de infospie:layer_riesgo_por_sequia_en_el_municipio_de_camiri__ptdi_8nyuu en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_por_sequia_en_el_municipio_de_camiri_ptdi_8nyuu/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Riesgo por sequía en el municipio de Camiri - PTDI"
    alt_label:
      - "infospie:layer_riesgo_por_sequia_en_el_municipio_de_camiri__ptdi_8nyuu"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_por_sequia_en_el_municipio_cf51474e2c4c"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_por_sequia_en_el_municipio_cf51474e2c4c/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 74059
      sha256: "4018868dfda77a526e9ee49070abb15b9043b8f0f0cdae478d5ce0b329784516"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_por_sequia_en_el_municipio_cf51474e2c4c/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 369458
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_por_sequia_en_el_municipio_cf51474e2c4c/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 135256
      sha256: "81beda3bd02dae019558e4bd965471417cd593537c8979a046fe201da139422c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_por_sequia_en_el_municipio_de_camiri_ptdi_8nyuu/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_por_sequia_en_el_municipio_de_camiri_ptdi_8nyuu/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_por_sequia_en_el_municipio_de_camiri_ptdi_8nyuu/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.698162, -20.241786, -63.2929, -19.860009]
---

# Riesgo por sequía en el municipio de Camiri - PTDI

El mapa describe el nivel de riesgo por sequía en el municipio de Camiri, según el PTDI 2021 - 2025.

## Ficha técnica

- **Capa original:** `infospie:layer_riesgo_por_sequia_en_el_municipio_de_camiri__ptdi_8nyuu`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_por_sequia_en_el_municipio_cf51474e2c4c`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_por_sequia_en_el_municipio_cf51474e2c4c)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 568
- **Extensión WGS84:** `[-63.698162, -20.241786, -63.2929, -19.860009]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_por_sequia_en_el_municipio_de_camiri_ptdi_8nyuu/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_por_sequia_en_el_municipio_cf51474e2c4c) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_por_sequia_en_el_municipio_cf51474e2c4c`).
[^metadata]: Metadatos de infospie:layer_riesgo_por_sequia_en_el_municipio_de_camiri__ptdi_8nyuu en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_por_sequia_en_el_municipio_de_camiri_ptdi_8nyuu/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_por_sequia_en_el_municipio_de_camiri_ptdi_8nyuu/datapackage.json`).
