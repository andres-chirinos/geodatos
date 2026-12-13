---
type: "Dataset"
title: "Cobertura de agua por municipio del 2023"
description: "El mapa presenta la cobertura de acceso a fuentes mejoradas de agua por municipio, actualizado a noviembre de 2023."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_agua_por_municipio_del_2023_b4ywd"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_agua_por_municipio_del_2023_b4ywd)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_agua_por_municipio_del_2023_b4ywd/metadata.json"
    title: "Metadatos de infospie:layer_cobertura_de_agua_por_municipio_del_2023_b4ywd en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_agua_por_municipio_del_2023_b4ywd/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cobertura de agua por municipio del 2023"
    alt_label:
      - "infospie:layer_cobertura_de_agua_por_municipio_del_2023_b4ywd"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_agua_por_municipio_del_2023_b4ywd"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_agua_por_municipio_del_2023_b4ywd/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7549075
      sha256: "8f041464ba6ae2dd4268e462fa9aabc0a28f8261d7cf42eb0e02722b9e7ae8c2"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_agua_por_municipio_del_2023_b4ywd/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 25206822
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_agua_por_municipio_del_2023_b4ywd/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1894431
      sha256: "c457f1890443bc57e979d62391679e3c07bf7b54e8a39ffd77040340ca021476"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_agua_por_municipio_del_2023_b4ywd/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_agua_por_municipio_del_2023_b4ywd/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_agua_por_municipio_del_2023_b4ywd/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Cobertura de agua por municipio del 2023

El mapa presenta la cobertura de acceso a fuentes mejoradas de agua por municipio, actualizado a noviembre de 2023.

## Ficha técnica

- **Capa original:** `infospie:layer_cobertura_de_agua_por_municipio_del_2023_b4ywd`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_agua_por_municipio_del_2023_b4ywd`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_agua_por_municipio_del_2023_b4ywd)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 349
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_agua_por_municipio_del_2023_b4ywd/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_agua_por_municipio_del_2023_b4ywd) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_agua_por_municipio_del_2023_b4ywd`).
[^metadata]: Metadatos de infospie:layer_cobertura_de_agua_por_municipio_del_2023_b4ywd en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_agua_por_municipio_del_2023_b4ywd/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_agua_por_municipio_del_2023_b4ywd/datapackage.json`).
