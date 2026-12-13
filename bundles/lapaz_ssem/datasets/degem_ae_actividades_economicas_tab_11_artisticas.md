---
type: "Dataset"
title: "ae_actividades_economicas_tab_11_artisticas"
description: "ae_actividades_economicas_tab_11_artisticas"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_ae_actividades_economicas_tab_11_artisticas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_degem_ae_actividades_economicas_tab_11_artisticas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_ae_actividades_economicas_tab_11_artisticas/metadata.json"
    title: "Metadatos de DEGEM:ae_actividades_economicas_tab_11_artisticas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_ae_actividades_economicas_tab_11_artisticas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "ae_actividades_economicas_tab_11_artisticas"
    alt_label:
      - "DEGEM:ae_actividades_economicas_tab_11_artisticas"
      - "geodatosbolivia_lapaz_ssem_degem_ae_actividades_economicas_tab_11_artisticas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_ae_actividades_economicas_tab_11_artisticas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3246233
      sha256: "1252442dd839535fe24e085fe86c2d36ee270a2835fee0429348cad92c02b20c"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_ae_actividades_economicas_tab_11_artisticas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 33887064
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_ae_actividades_economicas_tab_11_artisticas/dataset.pmtiles"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_ae_actividades_economicas_tab_11_artisticas/collection.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_ae_actividades_economicas_tab_11_artisticas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_ae_actividades_economicas_tab_11_artisticas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.510742, -17.23394, -66.884766, -13.892478]
---

# ae_actividades_economicas_tab_11_artisticas

ae_actividades_economicas_tab_11_artisticas

## Ficha técnica

- **Capa original:** `DEGEM:ae_actividades_economicas_tab_11_artisticas`[^metadata]
- **Fuente:** [Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz](../services/lapaz_ssem.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_ssem_degem_ae_actividades_economicas_tab_11_artisticas`](https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_ae_actividades_economicas_tab_11_artisticas)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 44224
- **Extensión WGS84:** `[-68.510742, -17.23394, -66.884766, -13.892478]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_ae_actividades_economicas_tab_11_artisticas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_degem_ae_actividades_economicas_tab_11_artisticas) (`https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_ae_actividades_economicas_tab_11_artisticas`).
[^metadata]: Metadatos de DEGEM:ae_actividades_economicas_tab_11_artisticas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_ae_actividades_economicas_tab_11_artisticas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_ae_actividades_economicas_tab_11_artisticas/datapackage.json`).
