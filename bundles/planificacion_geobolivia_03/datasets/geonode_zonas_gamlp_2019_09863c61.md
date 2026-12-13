---
type: "Dataset"
title: "Zonas Ciudad de La Paz, Bolivia (2020)"
description: "Información geográfica de las zonas que conforman la ciudad de Nuestra Señora de La Paz, aproximadamente 188 zonas delimitas de forma referencial, información obtenida por el Gobierno Autónomo Municipal de La Paz en fecha 20 octubre del 2020"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_zonas_gamlp_2019_09863c61"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_zonas_gamlp_2019_09863c61)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_zonas_gamlp_2019_09863c61/metadata.json"
    title: "Metadatos de geonode:zonas_gamlp_2019_09863c61 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_zonas_gamlp_2019_09863c61/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Zonas Ciudad de La Paz, Bolivia (2020)"
    alt_label:
      - "geonode:zonas_gamlp_2019_09863c61"
      - "geodatosbolivia_planificacion_geobolivia_geonode_zonas_gamlp_2019_09863c61"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_zonas_gamlp_2019_09863c61/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 229999
      sha256: "7ef993ff091e4a2deda3c0a30b9dab9f71d66bd104049fd2cfb4930edf25af33"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_zonas_gamlp_2019_09863c61/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 675031
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_zonas_gamlp_2019_09863c61/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 136268
      sha256: "ef19ade83f10fc2af430b2937a9b589353f8ebcacc198625f58906773cbb55f8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_zonas_gamlp_2019_09863c61/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_zonas_gamlp_2019_09863c61/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_zonas_gamlp_2019_09863c61/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.17166, -16.61701, -68.021067, -16.434466]
---

# Zonas Ciudad de La Paz, Bolivia (2020)

Información geográfica de las zonas que conforman la ciudad de Nuestra Señora de La Paz, aproximadamente 188 zonas delimitas de forma referencial, información obtenida por el Gobierno Autónomo Municipal de La Paz en fecha 20 octubre del 2020

## Ficha técnica

- **Capa original:** `geonode:zonas_gamlp_2019_09863c61`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_zonas_gamlp_2019_09863c61`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_zonas_gamlp_2019_09863c61)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 188
- **Extensión WGS84:** `[-68.17166, -16.61701, -68.021067, -16.434466]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_zonas_gamlp_2019_09863c61/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_zonas_gamlp_2019_09863c61) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_zonas_gamlp_2019_09863c61`).
[^metadata]: Metadatos de geonode:zonas_gamlp_2019_09863c61 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_zonas_gamlp_2019_09863c61/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_zonas_gamlp_2019_09863c61/datapackage.json`).
