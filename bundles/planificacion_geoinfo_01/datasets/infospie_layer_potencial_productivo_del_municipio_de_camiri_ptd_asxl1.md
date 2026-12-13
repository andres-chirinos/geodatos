---
type: "Dataset"
title: "Potencial Productivo del Municipio de Camiri - PTDI"
description: "El mapa describe la distribución de las diversas potencialidades productivas en el municipio de Camiri, en base al PTDI 2021 - 2025"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_potencial_productivo_del_municipio_2b7aacc3fd84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_potencial_productivo_del_municipio_2b7aacc3fd84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_potencial_productivo_del_municipio_de_camiri_ptd_asxl1/metadata.json"
    title: "Metadatos de infospie:layer_potencial_productivo_del_municipio_de_camiri__ptd_asxl1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_potencial_productivo_del_municipio_de_camiri_ptd_asxl1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Potencial Productivo del Municipio de Camiri - PTDI"
    alt_label:
      - "infospie:layer_potencial_productivo_del_municipio_de_camiri__ptd_asxl1"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_potencial_productivo_del_municipio_2b7aacc3fd84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_potencial_productivo_del_municipio_2b7aacc3fd84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 417030
      sha256: "7cc40cfd72d27a1a577dbc4d94302b2f3969ca265eaf88d0138abcf1987e948a"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_potencial_productivo_del_municipio_2b7aacc3fd84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1396347
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_potencial_productivo_del_municipio_2b7aacc3fd84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 221389
      sha256: "ff525e338ee04916eb9600c4beb5836a0f080655cadd464410dd68dc1d181702"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_potencial_productivo_del_municipio_de_camiri_ptd_asxl1/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_potencial_productivo_del_municipio_de_camiri_ptd_asxl1/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_potencial_productivo_del_municipio_de_camiri_ptd_asxl1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.698162, -20.241786, -63.2929, -19.860009]
---

# Potencial Productivo del Municipio de Camiri - PTDI

El mapa describe la distribución de las diversas potencialidades productivas en el municipio de Camiri, en base al PTDI 2021 - 2025

## Ficha técnica

- **Capa original:** `infospie:layer_potencial_productivo_del_municipio_de_camiri__ptd_asxl1`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_potencial_productivo_del_municipio_2b7aacc3fd84`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_potencial_productivo_del_municipio_2b7aacc3fd84)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 26
- **Extensión WGS84:** `[-63.698162, -20.241786, -63.2929, -19.860009]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_potencial_productivo_del_municipio_de_camiri_ptd_asxl1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_potencial_productivo_del_municipio_2b7aacc3fd84) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_potencial_productivo_del_municipio_2b7aacc3fd84`).
[^metadata]: Metadatos de infospie:layer_potencial_productivo_del_municipio_de_camiri__ptd_asxl1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_potencial_productivo_del_municipio_de_camiri_ptd_asxl1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_potencial_productivo_del_municipio_de_camiri_ptd_asxl1/datapackage.json`).
