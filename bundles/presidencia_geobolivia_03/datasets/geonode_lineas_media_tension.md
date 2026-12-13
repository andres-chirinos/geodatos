---
type: "Dataset"
title: "Red eléctrica de media tensión en Bolivia_ 2023"
description: "AUTORIDAD DE FISCALIZACIÓN Y CONTROL SOCIAL DE ELECTRICIDAD ADMINISTRACIÓN Y PROCESAMIENTO: UNIDAD DE COORDIANCIÓN REGULACIÓN Y TÉCNICA DISTRIBUCIÓN: EMPRESAS Y COOPERATIVAS DEL SECTOR ELÉCTRICO LÍNEA DE MEDIA TENSIÓN DE PROPIEDAD Y ADMINISTRADOS POR LAS EMPRESAS Y COOPERATIVAS DISTRIBUIDORAS, GEOG…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lineas_media_tension"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lineas_media_tension)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_media_tension/metadata.json"
    title: "Metadatos de geonode:lineas_media_tension en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_media_tension/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red eléctrica de media tensión en Bolivia_ 2023"
    alt_label:
      - "geonode:lineas_media_tension"
      - "geodatosbolivia_presidencia_geobolivia_geonode_lineas_media_tension"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lineas_media_tension/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 34221403
      sha256: "ff9735ff754b1b9bc7b11cccc8da17ad2726e0ce4cf6686ed6308ad459e125fd"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lineas_media_tension/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 404125605
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lineas_media_tension/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 7500083
      sha256: "80946e58e5a55ff02e70cb07562a48968d646af29a63d0ee5b7e355c8dc54ac1"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_media_tension/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_media_tension/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_media_tension/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.606243, -22.86506, -57.700456, -10.536979]
---

# Red eléctrica de media tensión en Bolivia_ 2023

AUTORIDAD DE FISCALIZACIÓN Y CONTROL SOCIAL DE ELECTRICIDAD ADMINISTRACIÓN Y PROCESAMIENTO: UNIDAD DE COORDIANCIÓN REGULACIÓN Y TÉCNICA DISTRIBUCIÓN: EMPRESAS Y COOPERATIVAS DEL SECTOR ELÉCTRICO LÍNEA DE MEDIA TENSIÓN DE PROPIEDAD Y ADMINISTRADOS POR LAS EMPRESAS Y COOPERATIVAS DISTRIBUIDORAS, GEOGRÁFICA, BOLIVIA INFORMACIÒN ORIGINAL MANEJADA EN BASES DE DATOS GEOGRÁFICAS DE ESRI, EN ADMINISTRADOR DE BASE DE DATOS POSTGRESQL

## Ficha técnica

- **Capa original:** `geonode:lineas_media_tension`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_lineas_media_tension`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lineas_media_tension)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 728021
- **Extensión WGS84:** `[-69.606243, -22.86506, -57.700456, -10.536979]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_media_tension/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lineas_media_tension) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lineas_media_tension`).
[^metadata]: Metadatos de geonode:lineas_media_tension en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_media_tension/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_media_tension/datapackage.json`).
