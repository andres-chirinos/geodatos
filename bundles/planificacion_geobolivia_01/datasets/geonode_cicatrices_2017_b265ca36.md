---
type: "Dataset"
title: "Cicatrices de quemas del año (2017)"
description: "Información muestra las cicatrices de quemas, elaboradda por la Fundación Amigos de la Naturaleza. (2020). Capas ráster de la detección de área Quemas para Bolivia del producto MCD64A1 a partir de imágenes MODIS [500m] desde 2001 a 2019. Bolivia [Disponible en: http://incendios.fan-bo.org/ Satrifo/…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cicatrices_2017_b265ca36"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cicatrices_2017_b265ca36)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cicatrices_2017_b265ca36/metadata.json"
    title: "Metadatos de geonode:cicatrices_2017_b265ca36 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cicatrices_2017_b265ca36/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cicatrices de quemas del año (2017)"
    alt_label:
      - "geonode:cicatrices_2017_b265ca36"
      - "geodatosbolivia_planificacion_geobolivia_geonode_cicatrices_2017_b265ca36"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cicatrices_2017_b265ca36/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 343751
      sha256: "837ae3eebdfd9c62ee659ac598c4aab39c7a068de75e58d826f47396a7cd32fe"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cicatrices_2017_b265ca36/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3650961
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cicatrices_2017_b265ca36/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 357860
      sha256: "c1b7b1fa619b058339f6c00aa7e6852745679ce999d67adac211294ae595f48e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cicatrices_2017_b265ca36/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cicatrices_2017_b265ca36/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cicatrices_2017_b265ca36/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.525391, -22.875977, -57.717285, -9.90332]
---

# Cicatrices de quemas del año (2017)

Información muestra las cicatrices de quemas, elaboradda por la Fundación Amigos de la Naturaleza. (2020). Capas ráster de la detección de área Quemas para Bolivia del producto MCD64A1 a partir de imágenes MODIS [500m] desde 2001 a 2019. Bolivia [Disponible en: http://incendios.fan-bo.org/ Satrifo/mapa-interactivo/ ].

## Ficha técnica

- **Capa original:** `geonode:cicatrices_2017_b265ca36`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_cicatrices_2017_b265ca36`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cicatrices_2017_b265ca36)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6967
- **Extensión WGS84:** `[-69.525391, -22.875977, -57.717285, -9.90332]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cicatrices_2017_b265ca36/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cicatrices_2017_b265ca36) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cicatrices_2017_b265ca36`).
[^metadata]: Metadatos de geonode:cicatrices_2017_b265ca36 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cicatrices_2017_b265ca36/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cicatrices_2017_b265ca36/datapackage.json`).
