---
type: "Dataset"
title: "Localización de Proyectos de Inversión de Riego Bolivia, 2017"
description: "Este mapa muestra la localización de los diferentes proyectos de inversión de riego en el territorio nacional, información actualizada a febrero del 2017. En el mundo la actividad agrícola está expuesta a condiciones climáticas adversas como la sequía, una opción para encarar este fenómeno es la in…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_proyectos_inv_riego_feb2017"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_proyectos_inv_riego_feb2017)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_inv_riego_feb2017/metadata.json"
    title: "Metadatos de geonode:proyectos_inv_riego_feb2017 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_inv_riego_feb2017/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de Proyectos de Inversión de Riego Bolivia, 2017"
    alt_label:
      - "geonode:proyectos_inv_riego_feb2017"
      - "geodatosbolivia_presidencia_geobolivia_geonode_proyectos_inv_riego_feb2017"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_proyectos_inv_riego_feb2017/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 50683
      sha256: "5461eac91393c460f7a6445a83c89f1bd9081028a195783d2ce550c4f1ca3d40"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_proyectos_inv_riego_feb2017/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 250804
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_proyectos_inv_riego_feb2017/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 61477
      sha256: "64da5ed009032067311c5f98b3aa239fe47ccbb632dbc7b866ccb156f067acf8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_inv_riego_feb2017/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_inv_riego_feb2017/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_inv_riego_feb2017/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.244338, -22.705939, -62.476136, -15.36833]
---

# Localización de Proyectos de Inversión de Riego Bolivia, 2017

Este mapa muestra la localización de los diferentes proyectos de inversión de riego en el territorio nacional, información actualizada a febrero del 2017. En el mundo la actividad agrícola está expuesta a condiciones climáticas adversas como la sequía, una opción para encarar este fenómeno es la incorporación del riego en la actividad agrícola para lograr de esta manera una mayor producción de sus cultivos, coadyuvando a para combatir la pobreza de las familias campesinas buscando incrementar sus ingresos económico.

## Ficha técnica

- **Capa original:** `geonode:proyectos_inv_riego_feb2017`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_proyectos_inv_riego_feb2017`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_proyectos_inv_riego_feb2017)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 414
- **Extensión WGS84:** `[-69.244338, -22.705939, -62.476136, -15.36833]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_inv_riego_feb2017/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_proyectos_inv_riego_feb2017) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_proyectos_inv_riego_feb2017`).
[^metadata]: Metadatos de geonode:proyectos_inv_riego_feb2017 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_inv_riego_feb2017/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_inv_riego_feb2017/datapackage.json`).
