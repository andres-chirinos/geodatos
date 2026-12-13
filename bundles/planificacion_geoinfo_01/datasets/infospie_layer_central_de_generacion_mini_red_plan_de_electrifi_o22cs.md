---
type: "Dataset"
title: "Central de Generación Mini Red - Plan de Electrificación Rural"
description: "Centrales de los proyectos de Mini Redes, en el Área Rural como resultado de la consultoría: \"Elaboración e Implementación del Plan Integrado Nacional de Electrificación Rural de Bolivia\", ejecutada por la empresa Waya Energy de España, respaldada por la Universidad de Comillas y financiada por el…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_central_de_generacion_mini_red_pla_2ca9fb88ee2c"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_central_de_generacion_mini_red_pla_2ca9fb88ee2c)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_central_de_generacion_mini_red_plan_de_electrifi_o22cs/metadata.json"
    title: "Metadatos de infospie:layer_central_de_generacion_mini_red__plan_de_electrifi_o22cs en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_central_de_generacion_mini_red_plan_de_electrifi_o22cs/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Central de Generación Mini Red - Plan de Electrificación Rural"
    alt_label:
      - "infospie:layer_central_de_generacion_mini_red__plan_de_electrifi_o22cs"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_central_de_generacion_mini_red_pla_2ca9fb88ee2c"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_central_de_generacion_mini_red_pla_2ca9fb88ee2c/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4944
      sha256: "e6e9a67bef2bc60c6f3716ea1b5a68864cb26aa345ef58f1c15d8e6e349552bb"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_central_de_generacion_mini_red_pla_2ca9fb88ee2c/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11343
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_central_de_generacion_mini_red_pla_2ca9fb88ee2c/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21939
      sha256: "e66812f77cb16d095e12bfc2693b1da33c8d37029f3accc20f6be2eefec772db"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_central_de_generacion_mini_red_plan_de_electrifi_o22cs/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_central_de_generacion_mini_red_plan_de_electrifi_o22cs/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_central_de_generacion_mini_red_plan_de_electrifi_o22cs/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.068435, -21.968929, -58.806656, -10.058572]
---

# Central de Generación Mini Red - Plan de Electrificación Rural

Centrales de los proyectos de Mini Redes, en el Área Rural como resultado de la consultoría: "Elaboración e Implementación del Plan Integrado Nacional de Electrificación Rural de Bolivia", ejecutada por la empresa Waya Energy de España, respaldada por la Universidad de Comillas y financiada por el Banco Interamericano de Desarrollo (BID), se aplicó el Modelo de Electrificación de Referencia (REM©MIT & IIT-Comillas).  Los principales objetivos del proyecto fueron:  Identificar zonas sin acceso eléctrico - Crear una plataforma de Electrificación Universal en Bolivia - Elaborar un plan maestro nacional y planes departamentales.

## Ficha técnica

- **Capa original:** `infospie:layer_central_de_generacion_mini_red__plan_de_electrifi_o22cs`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_central_de_generacion_mini_red_pla_2ca9fb88ee2c`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_central_de_generacion_mini_red_pla_2ca9fb88ee2c)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 36
- **Extensión WGS84:** `[-68.068435, -21.968929, -58.806656, -10.058572]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_central_de_generacion_mini_red_plan_de_electrifi_o22cs/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_central_de_generacion_mini_red_pla_2ca9fb88ee2c) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_central_de_generacion_mini_red_pla_2ca9fb88ee2c`).
[^metadata]: Metadatos de infospie:layer_central_de_generacion_mini_red__plan_de_electrifi_o22cs en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_central_de_generacion_mini_red_plan_de_electrifi_o22cs/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_central_de_generacion_mini_red_plan_de_electrifi_o22cs/datapackage.json`).
