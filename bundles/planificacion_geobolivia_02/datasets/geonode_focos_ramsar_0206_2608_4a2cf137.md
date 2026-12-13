---
type: "Dataset"
title: "Focos ramsar 0206 2608"
description: "Capa geográfica publicada en el catálogo local de GeoBolivia."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_focos_ramsar_0206_2608_4a2cf137"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_focos_ramsar_0206_2608_4a2cf137)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_ramsar_0206_2608_4a2cf137/metadata.json"
    title: "Metadatos de geonode:focos_ramsar_0206_2608_4a2cf137 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_ramsar_0206_2608_4a2cf137/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Focos ramsar 0206 2608"
    alt_label:
      - "geonode:focos_ramsar_0206_2608_4a2cf137"
      - "geodatosbolivia_planificacion_geobolivia_geonode_focos_ramsar_0206_2608_4a2cf137"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_focos_ramsar_0206_2608_4a2cf137/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 15962
      sha256: "90913d30a3308a9d52d41e002c4a56186a24e7ac3c62b66f8a94ec0e396859b7"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_focos_ramsar_0206_2608_4a2cf137/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 77456
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_focos_ramsar_0206_2608_4a2cf137/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 32914
      sha256: "b4183b888c585df65f838c7a8ff28fd27eb56082d434941922897a1926eb539e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_ramsar_0206_2608_4a2cf137/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_ramsar_0206_2608_4a2cf137/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_ramsar_0206_2608_4a2cf137/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.11569, -21.90932, -57.73134, -10.84366]
---

# Focos ramsar 0206 2608

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:focos_ramsar_0206_2608_4a2cf137`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_focos_ramsar_0206_2608_4a2cf137`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_focos_ramsar_0206_2608_4a2cf137)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 175
- **Extensión WGS84:** `[-69.11569, -21.90932, -57.73134, -10.84366]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_ramsar_0206_2608_4a2cf137/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_focos_ramsar_0206_2608_4a2cf137) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_focos_ramsar_0206_2608_4a2cf137`).
[^metadata]: Metadatos de geonode:focos_ramsar_0206_2608_4a2cf137 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_ramsar_0206_2608_4a2cf137/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_ramsar_0206_2608_4a2cf137/datapackage.json`).
