---
type: "Dataset"
title: "Cobertura de agua por municipio del 2024"
description: "El mapa presenta la cobertura de acceso a fuentes mejoradas de agua por municipio, actualizado al mes de abril de 2024."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_agua_por_municipio_del_2024_gxlez"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_agua_por_municipio_del_2024_gxlez)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_agua_por_municipio_del_2024_gxlez/metadata.json"
    title: "Metadatos de infospie:layer_cobertura_de_agua_por_municipio_del_2024_gxlez en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_agua_por_municipio_del_2024_gxlez/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cobertura de agua por municipio del 2024"
    alt_label:
      - "infospie:layer_cobertura_de_agua_por_municipio_del_2024_gxlez"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_agua_por_municipio_del_2024_gxlez"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_agua_por_municipio_del_2024_gxlez/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7351018
      sha256: "a8492e6c0e8389132836222e110dd66a6deab7f27bc5b7aca046c3b814fb2c08"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_agua_por_municipio_del_2024_gxlez/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 23690952
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_agua_por_municipio_del_2024_gxlez/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1984950
      sha256: "82bad981de4604dd52d0e5399d6f6f9672aa1bd0bf43324799326a8143600c80"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_agua_por_municipio_del_2024_gxlez/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_agua_por_municipio_del_2024_gxlez/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_agua_por_municipio_del_2024_gxlez/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Cobertura de agua por municipio del 2024

El mapa presenta la cobertura de acceso a fuentes mejoradas de agua por municipio, actualizado al mes de abril de 2024.

## Ficha técnica

- **Capa original:** `infospie:layer_cobertura_de_agua_por_municipio_del_2024_gxlez`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_agua_por_municipio_del_2024_gxlez`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_agua_por_municipio_del_2024_gxlez)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 340
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_agua_por_municipio_del_2024_gxlez/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_agua_por_municipio_del_2024_gxlez) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_agua_por_municipio_del_2024_gxlez`).
[^metadata]: Metadatos de infospie:layer_cobertura_de_agua_por_municipio_del_2024_gxlez en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_agua_por_municipio_del_2024_gxlez/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_agua_por_municipio_del_2024_gxlez/datapackage.json`).
