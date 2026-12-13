---
type: "Dataset"
title: "Autoidentificación aymara por comunidades (2001)"
description: "Población mayor de 15 años según autoidentificacion con pueblos originarios e indígenas aymaras (datos del Censo Nacional de Población y Vivienda 2001), por comunidad. Creado por el Centro para el Desarrollo y el Medio Ambiente de la Universidad de Berna (Suiza) en el marco de una consultoría para…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_aut_aymara_aa05bd1a"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_aut_aymara_aa05bd1a)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aut_aymara_aa05bd1a/metadata.json"
    title: "Metadatos de geonode:aut_aymara_aa05bd1a en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aut_aymara_aa05bd1a/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Autoidentificación aymara por comunidades (2001)"
    alt_label:
      - "geonode:aut_aymara_aa05bd1a"
      - "geodatosbolivia_planificacion_geobolivia_geonode_aut_aymara_aa05bd1a"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_aut_aymara_aa05bd1a/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8268308
      sha256: "4090bfa9ba7f0156d29b681973591a821a30aa0663559e126c7bded03edf0386"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_aut_aymara_aa05bd1a/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 31193441
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_aut_aymara_aa05bd1a/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 5872034
      sha256: "4db4d20e2eda727d43f9f254440d920071e5683089630fd7c9853ee77cd06796"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aut_aymara_aa05bd1a/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aut_aymara_aa05bd1a/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aut_aymara_aa05bd1a/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.642911, -22.903357, -57.454844, -9.669519]
---

# Autoidentificación aymara por comunidades (2001)

Población mayor de 15 años según autoidentificacion con pueblos originarios e indígenas aymaras (datos del Censo Nacional de Población y Vivienda 2001), por comunidad. Creado por el Centro para el Desarrollo y el Medio Ambiente de la Universidad de Berna (Suiza) en el marco de una consultoría para el Programa Nacional BioCulturas, apoyado por la Agencia Suiza para el Desarrollo y la Cooperación COSUDE.

## Ficha técnica

- **Capa original:** `geonode:aut_aymara_aa05bd1a`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_aut_aymara_aa05bd1a`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_aut_aymara_aa05bd1a)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14459
- **Extensión WGS84:** `[-69.642911, -22.903357, -57.454844, -9.669519]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aut_aymara_aa05bd1a/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_aut_aymara_aa05bd1a) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_aut_aymara_aa05bd1a`).
[^metadata]: Metadatos de geonode:aut_aymara_aa05bd1a en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aut_aymara_aa05bd1a/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aut_aymara_aa05bd1a/datapackage.json`).
