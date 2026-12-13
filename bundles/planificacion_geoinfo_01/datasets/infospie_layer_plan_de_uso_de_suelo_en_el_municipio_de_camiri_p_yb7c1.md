---
type: "Dataset"
title: "Plan de Uso de Suelo en el Municipio de Camiri - PTDI"
description: "Plan de Uso de Suelo en el Municipio de Camiri - PTDI"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_uso_de_suelo_en_el_municip_331e73df2edb"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_uso_de_suelo_en_el_municip_331e73df2edb)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_uso_de_suelo_en_el_municipio_de_camiri_p_yb7c1/metadata.json"
    title: "Metadatos de infospie:layer_plan_de_uso_de_suelo_en_el_municipio_de_camiri__p_yb7c1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_uso_de_suelo_en_el_municipio_de_camiri_p_yb7c1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan de Uso de Suelo en el Municipio de Camiri - PTDI"
    alt_label:
      - "infospie:layer_plan_de_uso_de_suelo_en_el_municipio_de_camiri__p_yb7c1"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_uso_de_suelo_en_el_municip_331e73df2edb"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_uso_de_suelo_en_el_municip_331e73df2edb/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 20551
      sha256: "c37d573cfad2d39b9e485b7e4fa186e874ac12f82902d240f38da7f985a94cd5"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_uso_de_suelo_en_el_municip_331e73df2edb/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 40900
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_uso_de_suelo_en_el_municip_331e73df2edb/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 46365
      sha256: "bbd37d777a629addee769562f5ff9d1ab8fae7ff349f2599cbe5ad824b075e4e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_uso_de_suelo_en_el_municipio_de_camiri_p_yb7c1/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_uso_de_suelo_en_el_municipio_de_camiri_p_yb7c1/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_uso_de_suelo_en_el_municipio_de_camiri_p_yb7c1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.698162, -20.241786, -63.2929, -19.860009]
---

# Plan de Uso de Suelo en el Municipio de Camiri - PTDI

Plan de Uso de Suelo en el Municipio de Camiri - PTDI

## Ficha técnica

- **Capa original:** `infospie:layer_plan_de_uso_de_suelo_en_el_municipio_de_camiri__p_yb7c1`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_uso_de_suelo_en_el_municip_331e73df2edb`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_uso_de_suelo_en_el_municip_331e73df2edb)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-63.698162, -20.241786, -63.2929, -19.860009]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_uso_de_suelo_en_el_municipio_de_camiri_p_yb7c1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_uso_de_suelo_en_el_municip_331e73df2edb) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_uso_de_suelo_en_el_municip_331e73df2edb`).
[^metadata]: Metadatos de infospie:layer_plan_de_uso_de_suelo_en_el_municipio_de_camiri__p_yb7c1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_uso_de_suelo_en_el_municipio_de_camiri_p_yb7c1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_uso_de_suelo_en_el_municipio_de_camiri_p_yb7c1/datapackage.json`).
