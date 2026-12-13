---
type: "Dataset"
title: "Cobertura de agua potable en (%) Bolivia (2001)"
description: "Información geoespacial del indicador de cobertura de agua potable por municipio, a partir de los cuales identifica municipios cuyo % de cobertura de agua potable es mínimo , para definir el nivel de inversión para el desarrollo y acortar las brechas existentes entre la cobertura de agua potable y…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_coberturadeaguapotableen2001_4464487d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_coberturadeaguapotableen2001_4464487d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_coberturadeaguapotableen2001_4464487d/metadata.json"
    title: "Metadatos de geonode:coberturadeaguapotableen2001_4464487d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_coberturadeaguapotableen2001_4464487d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cobertura de agua potable en (%) Bolivia (2001)"
    alt_label:
      - "geonode:coberturadeaguapotableen2001_4464487d"
      - "geodatosbolivia_planificacion_geobolivia_geonode_coberturadeaguapotableen2001_4464487d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_coberturadeaguapotableen2001_4464487d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7586694
      sha256: "b9b8a402dd628671d9602ad80d07db1b5d7cfc7ce2233741a0614dfb29e2b875"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_coberturadeaguapotableen2001_4464487d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 24555617
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_coberturadeaguapotableen2001_4464487d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2013814
      sha256: "202cb4ac8cf243c4cb54d012ca16651efb71f4b658cbdb97f179ca59597164d5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_coberturadeaguapotableen2001_4464487d/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_coberturadeaguapotableen2001_4464487d/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_coberturadeaguapotableen2001_4464487d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644955, -22.907245, -57.454433, -9.670213]
---

# Cobertura de agua potable en (%) Bolivia (2001)

Información geoespacial del indicador de cobertura de agua potable por municipio, a partir de los cuales identifica municipios cuyo % de cobertura de agua potable es mínimo , para definir el nivel de inversión para el desarrollo y acortar las brechas existentes entre la cobertura de agua potable y saneamiento. Elaborado por la Unidad de Análisis de Políticas Sociales y Económicas en 2006, tomando como referencia datos del año 2001.

## Ficha técnica

- **Capa original:** `geonode:coberturadeaguapotableen2001_4464487d`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_coberturadeaguapotableen2001_4464487d`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_coberturadeaguapotableen2001_4464487d)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 334
- **Extensión WGS84:** `[-69.644955, -22.907245, -57.454433, -9.670213]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_coberturadeaguapotableen2001_4464487d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_coberturadeaguapotableen2001_4464487d) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_coberturadeaguapotableen2001_4464487d`).
[^metadata]: Metadatos de geonode:coberturadeaguapotableen2001_4464487d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_coberturadeaguapotableen2001_4464487d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_coberturadeaguapotableen2001_4464487d/datapackage.json`).
