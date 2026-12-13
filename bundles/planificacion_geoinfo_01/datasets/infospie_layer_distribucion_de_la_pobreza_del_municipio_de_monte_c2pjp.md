---
type: "Dataset"
title: "Distribución de la Pobreza del Municipio de Montero - PTDI"
description: "El mapa muestra el índice de NBI clasificado según la distribución de la pobreza dentro del área urbana del municipio de Montero, según el PTDI 2021 - 2025"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_distribucion_de_la_pobreza_del_mun_14183c02e1a0"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_distribucion_de_la_pobreza_del_mun_14183c02e1a0)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_distribucion_de_la_pobreza_del_municipio_de_monte_c2pjp/metadata.json"
    title: "Metadatos de infospie:layer_distribucion_de_la_pobreza_del_municipio_de_monte_c2pjp en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_distribucion_de_la_pobreza_del_municipio_de_monte_c2pjp/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Distribución de la Pobreza del Municipio de Montero - PTDI"
    alt_label:
      - "infospie:layer_distribucion_de_la_pobreza_del_municipio_de_monte_c2pjp"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_distribucion_de_la_pobreza_del_mun_14183c02e1a0"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_distribucion_de_la_pobreza_del_mun_14183c02e1a0/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 941592
      sha256: "2cfa6f7dfabed87cd21561679f03feac62bced1eb77f1caea783334d43ee1f28"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_distribucion_de_la_pobreza_del_mun_14183c02e1a0/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3085598
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_distribucion_de_la_pobreza_del_mun_14183c02e1a0/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 282559
      sha256: "f28028ac294e2b9d36c4ef9369ea0a2f1a8a9b58d642aa8522c7b3d9bfbdf6cf"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_distribucion_de_la_pobreza_del_municipio_de_monte_c2pjp/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_distribucion_de_la_pobreza_del_municipio_de_monte_c2pjp/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_distribucion_de_la_pobreza_del_municipio_de_monte_c2pjp/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.291933, -17.391312, -63.214621, -17.29115]
---

# Distribución de la Pobreza del Municipio de Montero - PTDI

El mapa muestra el índice de NBI clasificado según la distribución de la pobreza dentro del área urbana del municipio de Montero, según el PTDI 2021 - 2025

## Ficha técnica

- **Capa original:** `infospie:layer_distribucion_de_la_pobreza_del_municipio_de_monte_c2pjp`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_distribucion_de_la_pobreza_del_mun_14183c02e1a0`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_distribucion_de_la_pobreza_del_mun_14183c02e1a0)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1940
- **Extensión WGS84:** `[-63.291933, -17.391312, -63.214621, -17.29115]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_distribucion_de_la_pobreza_del_municipio_de_monte_c2pjp/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_distribucion_de_la_pobreza_del_mun_14183c02e1a0) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_distribucion_de_la_pobreza_del_mun_14183c02e1a0`).
[^metadata]: Metadatos de infospie:layer_distribucion_de_la_pobreza_del_municipio_de_monte_c2pjp en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_distribucion_de_la_pobreza_del_municipio_de_monte_c2pjp/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_distribucion_de_la_pobreza_del_municipio_de_monte_c2pjp/datapackage.json`).
