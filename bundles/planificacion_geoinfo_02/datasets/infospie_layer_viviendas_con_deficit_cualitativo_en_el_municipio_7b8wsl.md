---
type: "Dataset"
title: "Viviendas con Déficit Cualitativo en el Municipio de Montero - PTDI"
description: "El mapa muestra el porcentaje de viviendas con déficit cualitativo en el municipio de Montero, este indicador ayuda a evaluar la calidad de las viviendas y las condiciones de vida de los residentes, según el PTDI 2021 - 2025."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_viviendas_con_deficit_cualitativo_f0e3e0b619f0"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_viviendas_con_deficit_cualitativo_f0e3e0b619f0)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_viviendas_con_deficit_cualitativo_en_el_municipio_7b8wsl/metadata.json"
    title: "Metadatos de infospie:layer_viviendas_con_deficit_cualitativo_en_el_municipio_7b8wsl en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_viviendas_con_deficit_cualitativo_en_el_municipio_7b8wsl/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Viviendas con Déficit Cualitativo en el Municipio de Montero - PTDI"
    alt_label:
      - "infospie:layer_viviendas_con_deficit_cualitativo_en_el_municipio_7b8wsl"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_viviendas_con_deficit_cualitativo_f0e3e0b619f0"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_viviendas_con_deficit_cualitativo_f0e3e0b619f0/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 851663
      sha256: "1a0917b0817283add14b7f7a51820df41de90c4f12564e8f766156d582da3bc6"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_viviendas_con_deficit_cualitativo_f0e3e0b619f0/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2261698
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_viviendas_con_deficit_cualitativo_f0e3e0b619f0/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 272162
      sha256: "4ec281332c3a0b4cef178cac89798e1165f456369f257200c595c42886d962f2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_viviendas_con_deficit_cualitativo_en_el_municipio_7b8wsl/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_viviendas_con_deficit_cualitativo_en_el_municipio_7b8wsl/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_viviendas_con_deficit_cualitativo_en_el_municipio_7b8wsl/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.291933, -17.391312, -63.214621, -17.29115]
---

# Viviendas con Déficit Cualitativo en el Municipio de Montero - PTDI

El mapa muestra el porcentaje de viviendas con déficit cualitativo en el municipio de Montero, este indicador ayuda a evaluar la calidad de las viviendas y las condiciones de vida de los residentes, según el PTDI 2021 - 2025.

## Ficha técnica

- **Capa original:** `infospie:layer_viviendas_con_deficit_cualitativo_en_el_municipio_7b8wsl`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_viviendas_con_deficit_cualitativo_f0e3e0b619f0`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_viviendas_con_deficit_cualitativo_f0e3e0b619f0)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1940
- **Extensión WGS84:** `[-63.291933, -17.391312, -63.214621, -17.29115]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_viviendas_con_deficit_cualitativo_en_el_municipio_7b8wsl/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_viviendas_con_deficit_cualitativo_f0e3e0b619f0) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_viviendas_con_deficit_cualitativo_f0e3e0b619f0`).
[^metadata]: Metadatos de infospie:layer_viviendas_con_deficit_cualitativo_en_el_municipio_7b8wsl en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_viviendas_con_deficit_cualitativo_en_el_municipio_7b8wsl/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_viviendas_con_deficit_cualitativo_en_el_municipio_7b8wsl/datapackage.json`).
