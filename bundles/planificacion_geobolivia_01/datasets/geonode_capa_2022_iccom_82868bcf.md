---
type: "Dataset"
title: "Indicadores de Contexto Comunitario (ICCOM) de la Vulnerabilidad a la Inseguridad Alimentaria - 2022"
description: "Información geográfica de los Indicadores de Contexto Comunitario (ICCOM) de la Vulnerabilidad a la Inseguridad Alimentaria elaborado por el Ministerio de Desarrollo Rural y Tierras (MDRyT) y el Programa Mundial de Alimentos (PMA), hasta junio, 2022. Es la base del Mapa de Vulnerabilidad y permitir…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_capa_2022_iccom_82868bcf"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_capa_2022_iccom_82868bcf)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_capa_2022_iccom_82868bcf/metadata.json"
    title: "Metadatos de geonode:capa_2022_iccom_82868bcf en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_capa_2022_iccom_82868bcf/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Indicadores de Contexto Comunitario (ICCOM) de la Vulnerabilidad a la Inseguridad Alimentaria - 2022"
    alt_label:
      - "geonode:capa_2022_iccom_82868bcf"
      - "geodatosbolivia_planificacion_geobolivia_geonode_capa_2022_iccom_82868bcf"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_capa_2022_iccom_82868bcf/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1766652
      sha256: "b6434eb1e73dcfb595e5f1b9bfda978f987f4c51cea79cadacbae8996952ec1b"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_capa_2022_iccom_82868bcf/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10704603
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_capa_2022_iccom_82868bcf/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 393291
      sha256: "31f53b98cfe00531990a53883b231bc8334676702a55ab35d573d1217355a6c5"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_capa_2022_iccom_82868bcf/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_capa_2022_iccom_82868bcf/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_capa_2022_iccom_82868bcf/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.555676, -22.851619, -57.564322, -9.678153]
---

# Indicadores de Contexto Comunitario (ICCOM) de la Vulnerabilidad a la Inseguridad Alimentaria - 2022

Información geográfica de los Indicadores de Contexto Comunitario (ICCOM) de la Vulnerabilidad a la Inseguridad Alimentaria elaborado por el Ministerio de Desarrollo Rural y Tierras (MDRyT) y el Programa Mundial de Alimentos (PMA), hasta junio, 2022. Es la base del Mapa de Vulnerabilidad y permitirá hacer seguimiento a estos indicadores.

## Ficha técnica

- **Capa original:** `geonode:capa_2022_iccom_82868bcf`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_capa_2022_iccom_82868bcf`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_capa_2022_iccom_82868bcf)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 22393
- **Extensión WGS84:** `[-69.555676, -22.851619, -57.564322, -9.678153]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_capa_2022_iccom_82868bcf/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_capa_2022_iccom_82868bcf) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_capa_2022_iccom_82868bcf`).
[^metadata]: Metadatos de geonode:capa_2022_iccom_82868bcf en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_capa_2022_iccom_82868bcf/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_capa_2022_iccom_82868bcf/datapackage.json`).
