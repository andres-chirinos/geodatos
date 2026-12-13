---
type: "Dataset"
title: "Autoidentificación mojeña por comunidades (2001)"
description: "Población mayor de 15 años según autoidentificacion con pueblos originarios e indígenas mojeños (datos del Censo Nacional de Población y Vivienda 2001), por comunidad. Creado por el Centro para el Desarrollo y el Medio Ambiente de la Universidad de Berna (Suiza) en el marco de una consultoría para…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_aut_mojeno_050f5901"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_aut_mojeno_050f5901)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aut_mojeno_050f5901/metadata.json"
    title: "Metadatos de geonode:aut_mojeno_050f5901 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aut_mojeno_050f5901/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Autoidentificación mojeña por comunidades (2001)"
    alt_label:
      - "geonode:aut_mojeno_050f5901"
      - "geodatosbolivia_planificacion_geobolivia_geonode_aut_mojeno_050f5901"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_aut_mojeno_050f5901/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8239623
      sha256: "f5c6d3287f4e11991591a2370aeb4604b190ef4d0494b00f00464ecb72603532"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_aut_mojeno_050f5901/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 31165756
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_aut_mojeno_050f5901/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 5607749
      sha256: "177b9095fe39fe29feaf9677b0cf880dbbd17fca028a516879b76a78f0a32e51"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aut_mojeno_050f5901/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aut_mojeno_050f5901/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aut_mojeno_050f5901/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.642911, -22.903357, -57.454844, -9.669519]
---

# Autoidentificación mojeña por comunidades (2001)

Población mayor de 15 años según autoidentificacion con pueblos originarios e indígenas mojeños (datos del Censo Nacional de Población y Vivienda 2001), por comunidad. Creado por el Centro para el Desarrollo y el Medio Ambiente de la Universidad de Berna (Suiza) en el marco de una consultoría para el Programa Nacional BioCulturas, apoyado por la Agencia Suiza para el Desarrollo y la Cooperación COSUDE.

## Ficha técnica

- **Capa original:** `geonode:aut_mojeno_050f5901`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_aut_mojeno_050f5901`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_aut_mojeno_050f5901)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14459
- **Extensión WGS84:** `[-69.642911, -22.903357, -57.454844, -9.669519]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aut_mojeno_050f5901/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_aut_mojeno_050f5901) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_aut_mojeno_050f5901`).
[^metadata]: Metadatos de geonode:aut_mojeno_050f5901 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aut_mojeno_050f5901/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aut_mojeno_050f5901/datapackage.json`).
