---
type: "Dataset"
title: "Cobertura de gas domiciliario en el municipio de Cochabamba - PTDI"
description: "El mapa muestra la cobertura de gas en el Municipio de Cochabamba."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_gas_domiciliario_en_e_f6a652dd4176"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_gas_domiciliario_en_e_f6a652dd4176)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_gas_domiciliario_en_el_municipio_de_au727/metadata.json"
    title: "Metadatos de infospie:layer_cobertura_de_gas_domiciliario_en_el_municipio_de__au727 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_gas_domiciliario_en_el_municipio_de_au727/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cobertura de gas domiciliario en el municipio de Cochabamba - PTDI"
    alt_label:
      - "infospie:layer_cobertura_de_gas_domiciliario_en_el_municipio_de__au727"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_gas_domiciliario_en_e_f6a652dd4176"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_gas_domiciliario_en_e_f6a652dd4176/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10511
      sha256: "c67e694f98f4cc220bd20b3c7ef235af846a71d3762069193dbbef12670dd643"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_gas_domiciliario_en_e_f6a652dd4176/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 19813
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_gas_domiciliario_en_e_f6a652dd4176/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26592
      sha256: "fbf0862944b94225be15af360626fb0210a3c91c85306e97fdfa3b6bbd809d84"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_gas_domiciliario_en_el_municipio_de_au727/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_gas_domiciliario_en_el_municipio_de_au727/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_gas_domiciliario_en_el_municipio_de_au727/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.20816, -17.45904, -66.107848, -17.335213]
---

# Cobertura de gas domiciliario en el municipio de Cochabamba - PTDI

El mapa muestra la cobertura de gas en el Municipio de Cochabamba.

## Ficha técnica

- **Capa original:** `infospie:layer_cobertura_de_gas_domiciliario_en_el_municipio_de__au727`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_gas_domiciliario_en_e_f6a652dd4176`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_gas_domiciliario_en_e_f6a652dd4176)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-66.20816, -17.45904, -66.107848, -17.335213]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_gas_domiciliario_en_el_municipio_de_au727/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_gas_domiciliario_en_e_f6a652dd4176) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_gas_domiciliario_en_e_f6a652dd4176`).
[^metadata]: Metadatos de infospie:layer_cobertura_de_gas_domiciliario_en_el_municipio_de__au727 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_gas_domiciliario_en_el_municipio_de_au727/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_gas_domiciliario_en_el_municipio_de_au727/datapackage.json`).
