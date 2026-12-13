---
type: "Dataset"
title: "Ubicación de Fondos Financieros Privados - FFPs en Bolivia (2013)"
description: "Información geográfica de la distribución espacial de las oficinas, agencias, puntos de atención, sucursales, ventanillas de atención y cajeros automáticos de las entidades financieras conocidas como Fondos Financieros Privados - FFPs en Bolivia. Elaborado por la Autoridad de Supervisión del Sistem…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_asfi_ffps_2013_792f7306"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_asfi_ffps_2013_792f7306)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asfi_ffps_2013_792f7306/metadata.json"
    title: "Metadatos de geonode:asfi_ffps_2013_792f7306 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asfi_ffps_2013_792f7306/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ubicación de Fondos Financieros Privados - FFPs en Bolivia (2013)"
    alt_label:
      - "geonode:asfi_ffps_2013_792f7306"
      - "geodatosbolivia_planificacion_geobolivia_geonode_asfi_ffps_2013_792f7306"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_asfi_ffps_2013_792f7306/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 63996
      sha256: "5cef91a5be3188d0ed49ddc23e75a258d2c3a171f57dd3d570cf81bdd3392814"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_asfi_ffps_2013_792f7306/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 400763
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_asfi_ffps_2013_792f7306/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 51122
      sha256: "c8a8b8f98b8761ca6a3ca086ef1e3ffcf1f89371551f46fbdcdadc54cf33a200"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asfi_ffps_2013_792f7306/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asfi_ffps_2013_792f7306/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asfi_ffps_2013_792f7306/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.252369, -22.734722, -57.710811, -10.818889]
---

# Ubicación de Fondos Financieros Privados - FFPs en Bolivia (2013)

Información geográfica de la distribución espacial de las oficinas, agencias, puntos de atención, sucursales, ventanillas de atención y cajeros automáticos de las entidades financieras conocidas como Fondos Financieros Privados - FFPs en Bolivia. Elaborado por la Autoridad de Supervisión del Sistema Financiero (ASFI) con datos actualizados a mayo de 2013.

## Ficha técnica

- **Capa original:** `geonode:asfi_ffps_2013_792f7306`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_asfi_ffps_2013_792f7306`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_asfi_ffps_2013_792f7306)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 760
- **Extensión WGS84:** `[-69.252369, -22.734722, -57.710811, -10.818889]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asfi_ffps_2013_792f7306/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_asfi_ffps_2013_792f7306) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_asfi_ffps_2013_792f7306`).
[^metadata]: Metadatos de geonode:asfi_ffps_2013_792f7306 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asfi_ffps_2013_792f7306/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asfi_ffps_2013_792f7306/datapackage.json`).
