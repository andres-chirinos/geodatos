---
type: "Dataset"
title: "Proyectos de Extensión de Redes - Plan de Electrificación Rural"
description: "Ubicación de las Redes de Media Tensión de los proyectos de Extensión de Redes (Un punto por Proyecto), en el Área Rural como resultado de la consultoría: \"Elaboración e Implementación del Plan Integrado Nacional de Electrificación Rural de Bolivia\", ejecutada por la empresa Waya Energy de España,…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_proyectos_de_extension_de_redes_pl_a4b6a3aeb666"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_proyectos_de_extension_de_redes_pl_a4b6a3aeb666)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_proyectos_de_extension_de_redes_plan_de_electrif_8t29ji/metadata.json"
    title: "Metadatos de infospie:layer_proyectos_de_extension_de_redes__plan_de_electrif_8t29ji en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_proyectos_de_extension_de_redes_plan_de_electrif_8t29ji/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Proyectos de Extensión de Redes - Plan de Electrificación Rural"
    alt_label:
      - "infospie:layer_proyectos_de_extension_de_redes__plan_de_electrif_8t29ji"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_proyectos_de_extension_de_redes_pl_a4b6a3aeb666"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_proyectos_de_extension_de_redes_pl_a4b6a3aeb666/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 306099
      sha256: "32993789a195211dd3c0ec42ac015b257db7d21421fd30fe556e6cd39acad69e"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_proyectos_de_extension_de_redes_pl_a4b6a3aeb666/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3515787
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_proyectos_de_extension_de_redes_pl_a4b6a3aeb666/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 386182
      sha256: "893cc8d7e3101f219c566b0d7a7e685d8804c7f723bc84accb2a8c3131e21e7a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_proyectos_de_extension_de_redes_plan_de_electrif_8t29ji/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_proyectos_de_extension_de_redes_plan_de_electrif_8t29ji/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_proyectos_de_extension_de_redes_plan_de_electrif_8t29ji/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.5981, -22.8504, -57.7282, -10.4269]
---

# Proyectos de Extensión de Redes - Plan de Electrificación Rural

Ubicación de las Redes de Media Tensión de los proyectos de Extensión de Redes (Un punto por Proyecto), en el Área Rural como resultado de la consultoría: "Elaboración e Implementación del Plan Integrado Nacional de Electrificación Rural de Bolivia", ejecutada por la empresa Waya Energy de España, respaldada por la Universidad de Comillas y financiada por el Banco Interamericano de Desarrollo (BID), se aplicó el Modelo de Electrificación de Referencia (REM©MIT & IIT-Comillas).  Los principales objetivos del proyecto fueron:  Identificar zonas sin acceso eléctrico - Crear una plataforma de Electrificación Universal en Bolivia - Elaborar un plan maestro nacional y planes departamentales.

## Ficha técnica

- **Capa original:** `infospie:layer_proyectos_de_extension_de_redes__plan_de_electrif_8t29ji`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_proyectos_de_extension_de_redes_pl_a4b6a3aeb666`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_proyectos_de_extension_de_redes_pl_a4b6a3aeb666)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7188
- **Extensión WGS84:** `[-69.5981, -22.8504, -57.7282, -10.4269]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_proyectos_de_extension_de_redes_plan_de_electrif_8t29ji/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_proyectos_de_extension_de_redes_pl_a4b6a3aeb666) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_proyectos_de_extension_de_redes_pl_a4b6a3aeb666`).
[^metadata]: Metadatos de infospie:layer_proyectos_de_extension_de_redes__plan_de_electrif_8t29ji en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_proyectos_de_extension_de_redes_plan_de_electrif_8t29ji/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_proyectos_de_extension_de_redes_plan_de_electrif_8t29ji/datapackage.json`).
