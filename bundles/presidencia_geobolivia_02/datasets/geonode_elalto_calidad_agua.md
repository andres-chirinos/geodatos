---
type: "Dataset"
title: "Mapa Calidad de Agua del Municipio El Alto 2015"
description: "La Información geográfica muestra la ubicación y características de la Calidad de Agua del Municipio de El Alto la informacion obtenida de EPSAS, fuente el Altas Geográfico del Municipio de El Alto presentado el año 2015 por la Infraestructura de Datos Espaciales - El Alto."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_calidad_agua"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_elalto_calidad_agua)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_calidad_agua/metadata.json"
    title: "Metadatos de geonode:elalto_calidad_agua en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_calidad_agua/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa Calidad de Agua del Municipio El Alto 2015"
    alt_label:
      - "geonode:elalto_calidad_agua"
      - "geodatosbolivia_presidencia_geobolivia_geonode_elalto_calidad_agua"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_calidad_agua/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5556
      sha256: "9792fa6e890bc02fdc2a3c0ceac638cb610f0dc7a05aec03016e00126772dfdd"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_calidad_agua/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 20309
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_calidad_agua/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21719
      sha256: "21e244efd9eed7a5196209d69a300dfd7b4b3c52150e64866843dbb09ab8fd10"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_calidad_agua/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_calidad_agua/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_calidad_agua/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.24912, -16.523742, -68.14841, -16.31534]
---

# Mapa Calidad de Agua del Municipio El Alto 2015

La Información geográfica muestra la ubicación y características de la Calidad de Agua del Municipio de El Alto  la informacion obtenida de EPSAS, fuente el Altas Geográfico del Municipio de El Alto presentado el año 2015 por la Infraestructura de Datos Espaciales - El Alto.

## Ficha técnica

- **Capa original:** `geonode:elalto_calidad_agua`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_elalto_calidad_agua`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_calidad_agua)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 50
- **Extensión WGS84:** `[-68.24912, -16.523742, -68.14841, -16.31534]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_calidad_agua/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_elalto_calidad_agua) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_calidad_agua`).
[^metadata]: Metadatos de geonode:elalto_calidad_agua en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_calidad_agua/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_calidad_agua/datapackage.json`).
