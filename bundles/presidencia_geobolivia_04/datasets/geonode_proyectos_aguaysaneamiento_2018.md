---
type: "Dataset"
title: "Proyectos de Agua Potable y Saneamiento Básico_ Bolivia 2018"
description: "El mapa muestra la distribución de los proyectos de agua potable y saneamiento básico en el territorio nacional, actualizado hasta el mes de marzo de la gestión 2018, proporcionados por el Viceministerio de Agua Potable y Saneamiento Básico (VAPSB), haciendo un total de 745 proyectos de tipos: Agua…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_proyectos_aguaysaneamiento_2018"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_proyectos_aguaysaneamiento_2018)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_aguaysaneamiento_2018/metadata.json"
    title: "Metadatos de geonode:proyectos_aguaysaneamiento_2018 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_aguaysaneamiento_2018/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Proyectos de Agua Potable y Saneamiento Básico_ Bolivia 2018"
    alt_label:
      - "geonode:proyectos_aguaysaneamiento_2018"
      - "geodatosbolivia_presidencia_geobolivia_geonode_proyectos_aguaysaneamiento_2018"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_proyectos_aguaysaneamiento_2018/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 74601
      sha256: "34ac5f97ee2a7d5e3500850dba39e363b63079bfd739fee1675ece9067fdd076"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_proyectos_aguaysaneamiento_2018/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 448692
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_proyectos_aguaysaneamiento_2018/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 45409
      sha256: "b5f30572c66ef9d736dfcb6cf5c30f2fcbb844982a25989115a5c9738b5e93c5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_aguaysaneamiento_2018/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_aguaysaneamiento_2018/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_aguaysaneamiento_2018/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.444035, -22.647944, -57.710961, -11.008]
---

# Proyectos de Agua Potable y Saneamiento Básico_ Bolivia 2018

El mapa muestra la distribución de los proyectos de agua potable y saneamiento básico en el territorio nacional, actualizado hasta el mes de marzo de la gestión 2018, proporcionados por el Viceministerio de Agua Potable y Saneamiento Básico (VAPSB), haciendo un total de 745 proyectos de tipos: Agua potable, Alcantarillado, Agua y saneamiento, a una escala aproximada 1:250.000.

## Ficha técnica

- **Capa original:** `geonode:proyectos_aguaysaneamiento_2018`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_proyectos_aguaysaneamiento_2018`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_proyectos_aguaysaneamiento_2018)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 745
- **Extensión WGS84:** `[-69.444035, -22.647944, -57.710961, -11.008]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_aguaysaneamiento_2018/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_proyectos_aguaysaneamiento_2018) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_proyectos_aguaysaneamiento_2018`).
[^metadata]: Metadatos de geonode:proyectos_aguaysaneamiento_2018 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_aguaysaneamiento_2018/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_aguaysaneamiento_2018/datapackage.json`).
