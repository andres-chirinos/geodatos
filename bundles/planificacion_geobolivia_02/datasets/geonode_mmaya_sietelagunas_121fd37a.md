---
type: "Dataset"
title: "Siete Lagunas - GAM La Paz"
description: "Información geográfica de las Siete Lagunas, creado a través de la Ordenanza Municipal Nº 147/2000 HAM-HCM 117/2000, se declara como patrimonio natural paisajístico del Municipio de La Paz para su conservación y protección."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_sietelagunas_121fd37a"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mmaya_sietelagunas_121fd37a)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_sietelagunas_121fd37a/metadata.json"
    title: "Metadatos de geonode:mmaya_sietelagunas_121fd37a en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_sietelagunas_121fd37a/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Siete Lagunas - GAM La Paz"
    alt_label:
      - "geonode:mmaya_sietelagunas_121fd37a"
      - "geodatosbolivia_planificacion_geobolivia_geonode_mmaya_sietelagunas_121fd37a"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_sietelagunas_121fd37a/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6422
      sha256: "15b228f466ebeb885ddd4ebd78a4e56cf15b07ba08e00c7b9db510ba9c842b4c"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_sietelagunas_121fd37a/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4973
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_sietelagunas_121fd37a/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17857
      sha256: "46fb018e295be4421f583f99f8fa7fe205f58399f28768e1a0298d60dada8f4c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_sietelagunas_121fd37a/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_sietelagunas_121fd37a/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_sietelagunas_121fd37a/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.153113, -16.444263, -68.129567, -16.42464]
---

# Siete Lagunas - GAM La Paz

Información geográfica de las Siete Lagunas, creado a través de la Ordenanza Municipal Nº 147/2000 HAM-HCM 117/2000, se declara como patrimonio natural paisajístico del Municipio de La Paz para su conservación y protección.

## Ficha técnica

- **Capa original:** `geonode:mmaya_sietelagunas_121fd37a`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_mmaya_sietelagunas_121fd37a`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_sietelagunas_121fd37a)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-68.153113, -16.444263, -68.129567, -16.42464]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_sietelagunas_121fd37a/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mmaya_sietelagunas_121fd37a) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_sietelagunas_121fd37a`).
[^metadata]: Metadatos de geonode:mmaya_sietelagunas_121fd37a en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_sietelagunas_121fd37a/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_sietelagunas_121fd37a/datapackage.json`).
