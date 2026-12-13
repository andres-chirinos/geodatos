---
type: "Dataset"
title: "Red Hídrica Secundaria Municipio de Camiri - PTDI"
description: "El mapa muestra la red hídrica secundaria del municipio de Camiri, según datos del PTDI 2021 - 2025"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_red_hidrica_secundaria_municipio_d_f06d062d82da"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_red_hidrica_secundaria_municipio_d_f06d062d82da)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_hidrica_secundaria_municipio_de_camiri_ptdi_kkr48f/metadata.json"
    title: "Metadatos de infospie:layer_red_hidrica_secundaria_municipio_de_camiri__ptdi_kkr48f en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_hidrica_secundaria_municipio_de_camiri_ptdi_kkr48f/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red Hídrica Secundaria Municipio de Camiri - PTDI"
    alt_label:
      - "infospie:layer_red_hidrica_secundaria_municipio_de_camiri__ptdi_kkr48f"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_red_hidrica_secundaria_municipio_d_f06d062d82da"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_red_hidrica_secundaria_municipio_d_f06d062d82da/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 863353
      sha256: "918a9432d76c787d8056cc9cb9c739bfee251a0d349b3b2284a5ef5a21496bd9"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_red_hidrica_secundaria_municipio_d_f06d062d82da/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1864816
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_red_hidrica_secundaria_municipio_d_f06d062d82da/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 128937
      sha256: "49368a795030f8e38d0f7c94bfd9e7031a400ba669e87b513deebe101c5eb93d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_hidrica_secundaria_municipio_de_camiri_ptdi_kkr48f/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_hidrica_secundaria_municipio_de_camiri_ptdi_kkr48f/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_hidrica_secundaria_municipio_de_camiri_ptdi_kkr48f/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.694912, -20.220439, -63.295034, -19.865268]
---

# Red Hídrica Secundaria Municipio de Camiri - PTDI

El mapa muestra la red hídrica secundaria del municipio de Camiri, según datos del PTDI 2021 - 2025

## Ficha técnica

- **Capa original:** `infospie:layer_red_hidrica_secundaria_municipio_de_camiri__ptdi_kkr48f`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_red_hidrica_secundaria_municipio_d_f06d062d82da`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_red_hidrica_secundaria_municipio_d_f06d062d82da)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 35
- **Extensión WGS84:** `[-63.694912, -20.220439, -63.295034, -19.865268]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_hidrica_secundaria_municipio_de_camiri_ptdi_kkr48f/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_red_hidrica_secundaria_municipio_d_f06d062d82da) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_red_hidrica_secundaria_municipio_d_f06d062d82da`).
[^metadata]: Metadatos de infospie:layer_red_hidrica_secundaria_municipio_de_camiri__ptdi_kkr48f en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_hidrica_secundaria_municipio_de_camiri_ptdi_kkr48f/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_hidrica_secundaria_municipio_de_camiri_ptdi_kkr48f/datapackage.json`).
