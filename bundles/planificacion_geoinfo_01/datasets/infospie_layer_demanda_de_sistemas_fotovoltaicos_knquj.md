---
type: "Dataset"
title: "Demanda de Sistemas Fotovoltaicos"
description: "Sistemas Fotovoltaicos en el Área Rural como resultado de la consultoría: \"Elaboración e Implementación del Plan Integrado Nacional de Electrificación Rural de Bolivia\", ejecutada por la empresa Waya Energy de España, respaldada por la Universidad de Comillas y financiada por el Banco Interamerican…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_demanda_de_sistemas_fotovoltaicos_knquj"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_demanda_de_sistemas_fotovoltaicos_knquj)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_demanda_de_sistemas_fotovoltaicos_knquj/metadata.json"
    title: "Metadatos de infospie:layer_demanda_de_sistemas_fotovoltaicos_knquj en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_demanda_de_sistemas_fotovoltaicos_knquj/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Demanda de Sistemas Fotovoltaicos"
    alt_label:
      - "infospie:layer_demanda_de_sistemas_fotovoltaicos_knquj"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_demanda_de_sistemas_fotovoltaicos_knquj"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_demanda_de_sistemas_fotovoltaicos_knquj/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2995561
      sha256: "597027fc030d5db351cce77a1624395672d806bcdf578a134b36d69084571a07"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_demanda_de_sistemas_fotovoltaicos_knquj/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 37540925
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_demanda_de_sistemas_fotovoltaicos_knquj/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1744939
      sha256: "d1b1daeee09b0fa91744172c0647b7e1ffb236ebb8bb9d22b685ddef7f8390b4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_demanda_de_sistemas_fotovoltaicos_knquj/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_demanda_de_sistemas_fotovoltaicos_knquj/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_demanda_de_sistemas_fotovoltaicos_knquj/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.5422, -22.8895, -57.5068, -9.7161]
---

# Demanda de Sistemas Fotovoltaicos

Sistemas Fotovoltaicos en el Área Rural como resultado de la consultoría: "Elaboración e Implementación del Plan Integrado Nacional de Electrificación Rural de Bolivia", ejecutada por la empresa Waya Energy de España, respaldada por la Universidad de Comillas y financiada por el Banco Interamericano de Desarrollo (BID), se aplicó el Modelo de Electrificación de Referencia (REM©MIT & IIT-Comillas).  Los principales objetivos del proyecto fueron:  Identificar zonas sin acceso eléctrico - Crear una plataforma de Electrificación Universal en Bolivia - Elaborar un plan maestro nacional y planes departamentales.

## Ficha técnica

- **Capa original:** `infospie:layer_demanda_de_sistemas_fotovoltaicos_knquj`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_demanda_de_sistemas_fotovoltaicos_knquj`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_demanda_de_sistemas_fotovoltaicos_knquj)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 114476
- **Extensión WGS84:** `[-69.5422, -22.8895, -57.5068, -9.7161]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_demanda_de_sistemas_fotovoltaicos_knquj/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_demanda_de_sistemas_fotovoltaicos_knquj) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_demanda_de_sistemas_fotovoltaicos_knquj`).
[^metadata]: Metadatos de infospie:layer_demanda_de_sistemas_fotovoltaicos_knquj en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_demanda_de_sistemas_fotovoltaicos_knquj/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_demanda_de_sistemas_fotovoltaicos_knquj/datapackage.json`).
