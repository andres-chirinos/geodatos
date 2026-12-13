---
type: "Dataset"
title: "Plan de Desmonte"
description: "El mapa muestra la distribución de los Planes de Desmonte (PDM) en el territorio nacional."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_desmonte_ycbpr"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_desmonte_ycbpr)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_desmonte_ycbpr/metadata.json"
    title: "Metadatos de infospie:layer_plan_de_desmonte_ycbpr en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_desmonte_ycbpr/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan de Desmonte"
    alt_label:
      - "infospie:layer_plan_de_desmonte_ycbpr"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_desmonte_ycbpr"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_desmonte_ycbpr/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1747923
      sha256: "25cc9ad9046afa2e1d57a845ab1b5d94ba1064d0e45fd1b8f41bf23927327c8e"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_desmonte_ycbpr/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7553207
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_desmonte_ycbpr/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 478202
      sha256: "7152a295d795d247b1ee26388273285e897c1b4358a1e0b8ec1713d96b1cca58"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_desmonte_ycbpr/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_desmonte_ycbpr/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_desmonte_ycbpr/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.439206, -22.730196, -57.604395, -10.17255]
---

# Plan de Desmonte

El mapa muestra la distribución de los Planes de Desmonte (PDM) en el territorio nacional.

## Ficha técnica

- **Capa original:** `infospie:layer_plan_de_desmonte_ycbpr`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_desmonte_ycbpr`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_desmonte_ycbpr)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 11346
- **Extensión WGS84:** `[-69.439206, -22.730196, -57.604395, -10.17255]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_desmonte_ycbpr/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_desmonte_ycbpr) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_desmonte_ycbpr`).
[^metadata]: Metadatos de infospie:layer_plan_de_desmonte_ycbpr en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_desmonte_ycbpr/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_desmonte_ycbpr/datapackage.json`).
