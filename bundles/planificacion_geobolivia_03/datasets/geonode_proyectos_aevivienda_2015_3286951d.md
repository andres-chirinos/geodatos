---
type: "Dataset"
title: "Identificación de intervención a nivel Municipal de los Proyectos de la Agencia Estatal de Vivienda en los estados referentes a cada proyecto, 2015."
description: "Identificación de intervención a nivel Municipal de los Proyectos de la Agencia Estatal de Vivienda en los estados referentes a cada proyecto."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_proyectos_aevivienda_2015_3286951d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_proyectos_aevivienda_2015_3286951d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos_aevivienda_2015_3286951d/metadata.json"
    title: "Metadatos de geonode:proyectos_aevivienda_2015_3286951d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos_aevivienda_2015_3286951d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Identificación de intervención a nivel Municipal de los Proyectos de la Agencia Estatal de Vivienda en los estados referentes a cada proyecto, 2015."
    alt_label:
      - "geonode:proyectos_aevivienda_2015_3286951d"
      - "geodatosbolivia_planificacion_geobolivia_geonode_proyectos_aevivienda_2015_3286951d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_proyectos_aevivienda_2015_3286951d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 22719
      sha256: "069b74169c08cfb51d9ed827ef62b7e5552fde11befe7de5a7cd1b45432be7de"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_proyectos_aevivienda_2015_3286951d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 123692
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_proyectos_aevivienda_2015_3286951d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 32610
      sha256: "bfcf3b27b0ee8b3cc73bc5a15fb845a0278713fd7ee4cf3b9b0e63c4453c3caa"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos_aevivienda_2015_3286951d/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos_aevivienda_2015_3286951d/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos_aevivienda_2015_3286951d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.252054, -22.016157, -58.613773, -10.822778]
---

# Identificación de intervención a nivel Municipal de los Proyectos de la Agencia Estatal de Vivienda en los estados referentes a cada proyecto, 2015.

Identificación de intervención a nivel Municipal de los Proyectos de la Agencia Estatal de Vivienda en los estados referentes a cada proyecto.

## Ficha técnica

- **Capa original:** `geonode:proyectos_aevivienda_2015_3286951d`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_proyectos_aevivienda_2015_3286951d`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_proyectos_aevivienda_2015_3286951d)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 241
- **Extensión WGS84:** `[-69.252054, -22.016157, -58.613773, -10.822778]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos_aevivienda_2015_3286951d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_proyectos_aevivienda_2015_3286951d) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_proyectos_aevivienda_2015_3286951d`).
[^metadata]: Metadatos de geonode:proyectos_aevivienda_2015_3286951d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos_aevivienda_2015_3286951d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos_aevivienda_2015_3286951d/datapackage.json`).
