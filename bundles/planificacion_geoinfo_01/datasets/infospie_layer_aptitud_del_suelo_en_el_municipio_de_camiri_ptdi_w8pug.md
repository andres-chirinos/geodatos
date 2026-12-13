---
type: "Dataset"
title: "Aptitud del Suelo en el Municipio de Camiri - PTDI"
description: "El mapa muestra la aptitud del suelo en el municipio de Camiri en el departamento de Santa Cruz, reporta actividad agrícola en diferentes sectores, en base al PTDI 2021 - 2025"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_aptitud_del_suelo_en_el_municipio_3c188963505b"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_aptitud_del_suelo_en_el_municipio_3c188963505b)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_aptitud_del_suelo_en_el_municipio_de_camiri_ptdi_w8pug/metadata.json"
    title: "Metadatos de infospie:layer_aptitud_del_suelo_en_el_municipio_de_camiri__ptdi_w8pug en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_aptitud_del_suelo_en_el_municipio_de_camiri_ptdi_w8pug/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Aptitud del Suelo en el Municipio de Camiri - PTDI"
    alt_label:
      - "infospie:layer_aptitud_del_suelo_en_el_municipio_de_camiri__ptdi_w8pug"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_aptitud_del_suelo_en_el_municipio_3c188963505b"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_aptitud_del_suelo_en_el_municipio_3c188963505b/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 76537
      sha256: "e2acc3c56aa374e8132b534fe813685ab2bf0b1d5ad93f0ef461bd9ceb87a1f2"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_aptitud_del_suelo_en_el_municipio_3c188963505b/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 282971
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_aptitud_del_suelo_en_el_municipio_3c188963505b/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 117130
      sha256: "dd68c7ef98b9a826299c6340645020739298668508d795237195b0a5edceedc3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_aptitud_del_suelo_en_el_municipio_de_camiri_ptdi_w8pug/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_aptitud_del_suelo_en_el_municipio_de_camiri_ptdi_w8pug/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_aptitud_del_suelo_en_el_municipio_de_camiri_ptdi_w8pug/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.698162, -20.241786, -63.2929, -19.860009]
---

# Aptitud del Suelo en el Municipio de Camiri - PTDI

El mapa muestra la aptitud del suelo en el municipio de Camiri en el departamento de Santa Cruz, reporta actividad agrícola en diferentes sectores, en base al PTDI 2021 - 2025

## Ficha técnica

- **Capa original:** `infospie:layer_aptitud_del_suelo_en_el_municipio_de_camiri__ptdi_w8pug`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_aptitud_del_suelo_en_el_municipio_3c188963505b`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_aptitud_del_suelo_en_el_municipio_3c188963505b)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 56
- **Extensión WGS84:** `[-63.698162, -20.241786, -63.2929, -19.860009]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_aptitud_del_suelo_en_el_municipio_de_camiri_ptdi_w8pug/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_aptitud_del_suelo_en_el_municipio_3c188963505b) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_aptitud_del_suelo_en_el_municipio_3c188963505b`).
[^metadata]: Metadatos de infospie:layer_aptitud_del_suelo_en_el_municipio_de_camiri__ptdi_w8pug en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_aptitud_del_suelo_en_el_municipio_de_camiri_ptdi_w8pug/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_aptitud_del_suelo_en_el_municipio_de_camiri_ptdi_w8pug/datapackage.json`).
