---
type: "Dataset"
title: "Centros de transformación Mini Redes - Plan de Electrificación Rural"
description: "Centros de Transformación de los proyectos de Mini Redes, en el Área Rural como resultado de la consultoría: \"Elaboración e Implementación del Plan Integrado Nacional de Electrificación Rural de Bolivia\", ejecutada por la empresa Waya Energy de España, respaldada por la Universidad de Comillas y fi…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_de_transformacion_mini_red_0135b829d81f"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_de_transformacion_mini_red_0135b829d81f)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_de_transformacion_mini_redes_plan_de_ele_t2wft/metadata.json"
    title: "Metadatos de infospie:layer_centros_de_transformacion_mini_redes__plan_de_ele_t2wft en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_de_transformacion_mini_redes_plan_de_ele_t2wft/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Centros de transformación Mini Redes - Plan de Electrificación Rural"
    alt_label:
      - "infospie:layer_centros_de_transformacion_mini_redes__plan_de_ele_t2wft"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_de_transformacion_mini_red_0135b829d81f"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_de_transformacion_mini_red_0135b829d81f/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3838
      sha256: "783fd5b0b2cdf280627d8892d32e8c21323e2432cdb0219f6271fecf4e499864"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_de_transformacion_mini_red_0135b829d81f/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5964
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_de_transformacion_mini_red_0135b829d81f/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20008
      sha256: "4b365b51657f448952e00b44e8aa48ddf46c8a173c103ce753f2249a0979d41d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_de_transformacion_mini_redes_plan_de_ele_t2wft/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_de_transformacion_mini_redes_plan_de_ele_t2wft/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_de_transformacion_mini_redes_plan_de_ele_t2wft/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.473052, -17.483051, -60.565833, -10.330324]
---

# Centros de transformación Mini Redes - Plan de Electrificación Rural

Centros de Transformación de los proyectos de Mini Redes, en el Área Rural como resultado de la consultoría: "Elaboración e Implementación del Plan Integrado Nacional de Electrificación Rural de Bolivia", ejecutada por la empresa Waya Energy de España, respaldada por la Universidad de Comillas y financiada por el Banco Interamericano de Desarrollo (BID), se aplicó el Modelo de Electrificación de Referencia (REM©MIT & IIT-Comillas). Los principales objetivos del proyecto fueron: Identificar zonas sin acceso eléctrico - Crear una plataforma de Electrificación Universal en Bolivia - Elaborar un plan maestro nacional y planes departamentales.

## Ficha técnica

- **Capa original:** `infospie:layer_centros_de_transformacion_mini_redes__plan_de_ele_t2wft`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_de_transformacion_mini_red_0135b829d81f`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_de_transformacion_mini_red_0135b829d81f)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 18
- **Extensión WGS84:** `[-66.473052, -17.483051, -60.565833, -10.330324]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_de_transformacion_mini_redes_plan_de_ele_t2wft/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_de_transformacion_mini_red_0135b829d81f) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_de_transformacion_mini_red_0135b829d81f`).
[^metadata]: Metadatos de infospie:layer_centros_de_transformacion_mini_redes__plan_de_ele_t2wft en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_de_transformacion_mini_redes_plan_de_ele_t2wft/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_de_transformacion_mini_redes_plan_de_ele_t2wft/datapackage.json`).
