---
type: "Dataset"
title: "layer_plan_de_uso_de_suelos_de_pando_edknv"
description: "Capa vectorial infospie:layer_plan_de_uso_de_suelos_de_pando_edknv de Sistema GeoInfo del Ministerio de Planificación archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_uso_de_suelos_de_pando_edknv"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_uso_de_suelos_de_pando_edknv)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_uso_de_suelos_de_pando_edknv/metadata.json"
    title: "Metadatos de infospie:layer_plan_de_uso_de_suelos_de_pando_edknv en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_uso_de_suelos_de_pando_edknv/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_plan_de_uso_de_suelos_de_pando_edknv"
    alt_label:
      - "infospie:layer_plan_de_uso_de_suelos_de_pando_edknv"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_uso_de_suelos_de_pando_edknv"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_uso_de_suelos_de_pando_edknv/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 797570
      sha256: "28d80b292f999bd76df09f4ae9fbefae569012d20954f58dba08596af88a9303"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_uso_de_suelos_de_pando_edknv/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2495406
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_uso_de_suelos_de_pando_edknv/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 328882
      sha256: "c9409a4b96a0ce37d57089c3da8ea74458e6620bc25c72eb48fa57743c437756"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_uso_de_suelos_de_pando_edknv/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_uso_de_suelos_de_pando_edknv/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_uso_de_suelos_de_pando_edknv/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.562865, -12.502481, -65.28681, -9.677041]
---

# layer_plan_de_uso_de_suelos_de_pando_edknv

Capa vectorial infospie:layer_plan_de_uso_de_suelos_de_pando_edknv de Sistema GeoInfo del Ministerio de Planificación archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infospie:layer_plan_de_uso_de_suelos_de_pando_edknv`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_uso_de_suelos_de_pando_edknv`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_uso_de_suelos_de_pando_edknv)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 212
- **Extensión WGS84:** `[-69.562865, -12.502481, -65.28681, -9.677041]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_uso_de_suelos_de_pando_edknv/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_uso_de_suelos_de_pando_edknv) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_uso_de_suelos_de_pando_edknv`).
[^metadata]: Metadatos de infospie:layer_plan_de_uso_de_suelos_de_pando_edknv en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_uso_de_suelos_de_pando_edknv/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_uso_de_suelos_de_pando_edknv/datapackage.json`).
