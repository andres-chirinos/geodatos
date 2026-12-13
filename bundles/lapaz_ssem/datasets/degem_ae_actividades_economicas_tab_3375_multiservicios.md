---
type: "Dataset"
title: "ae_actividades_economicas_tab_3375_multiservicios"
description: "Capa vectorial DEGEM:ae_actividades_economicas_tab_3375_multiservicios de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_ssem"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_ae_actividades_economicas_tab_3375_multiservicios"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_degem_ae_actividades_economicas_tab_3375_multiservicios)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_ae_actividades_economicas_tab_3375_multiservicios/metadata.json"
    title: "Metadatos de DEGEM:ae_actividades_economicas_tab_3375_multiservicios en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_ae_actividades_economicas_tab_3375_multiservicios/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "ae_actividades_economicas_tab_3375_multiservicios"
    alt_label:
      - "DEGEM:ae_actividades_economicas_tab_3375_multiservicios"
      - "geodatosbolivia_lapaz_ssem_degem_ae_actividades_economicas_tab_3375_multiservicios"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_ae_actividades_economicas_tab_3375_multiservicios/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3251559
      sha256: "e65da802fdbfac8d9732f5318bc9e46282cdf45dcfcae09f20e2281f73d02203"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_ae_actividades_economicas_tab_3375_multiservicios/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 34141375
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_ae_actividades_economicas_tab_3375_multiservicios/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 141061
      sha256: "a98185345b1739bb1c3704ad097a988e6c209a502ff7dee263a5a9b111170209"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_ssem.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_ae_actividades_economicas_tab_3375_multiservicios/collection.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_ae_actividades_economicas_tab_3375_multiservicios/datapackage.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_ae_actividades_economicas_tab_3375_multiservicios/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.510742, -17.23394, -66.884766, -13.892478]
---

# ae_actividades_economicas_tab_3375_multiservicios

Capa vectorial DEGEM:ae_actividades_economicas_tab_3375_multiservicios de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `DEGEM:ae_actividades_economicas_tab_3375_multiservicios`[^metadata]
- **Fuente:** [Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz](../services/lapaz_ssem.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_ssem_degem_ae_actividades_economicas_tab_3375_multiservicios`](https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_ae_actividades_economicas_tab_3375_multiservicios)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 44224
- **Extensión WGS84:** `[-68.510742, -17.23394, -66.884766, -13.892478]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_ae_actividades_economicas_tab_3375_multiservicios/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_degem_ae_actividades_economicas_tab_3375_multiservicios) (`https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_ae_actividades_economicas_tab_3375_multiservicios`).
[^metadata]: Metadatos de DEGEM:ae_actividades_economicas_tab_3375_multiservicios en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_ae_actividades_economicas_tab_3375_multiservicios/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_ae_actividades_economicas_tab_3375_multiservicios/datapackage.json`).
