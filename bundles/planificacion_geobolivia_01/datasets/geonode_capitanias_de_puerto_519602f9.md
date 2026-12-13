---
type: "Dataset"
title: "Capitanías de Puerto del Estado Plurinacional de Bolivia (2016)"
description: "Información geoespacial de la distribución de las capitanias de puertos en el territorio nacional que son un lugar natural o artificial mejorado para proveer protección a los barcos que permita el anclaje y atrancamiento con instalaciones para carga y descarga Elaborado y digitalizado en el año 201…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_capitanias_de_puerto_519602f9"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_capitanias_de_puerto_519602f9)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_capitanias_de_puerto_519602f9/metadata.json"
    title: "Metadatos de geonode:capitanias_de_puerto_519602f9 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_capitanias_de_puerto_519602f9/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Capitanías de Puerto del Estado Plurinacional de Bolivia (2016)"
    alt_label:
      - "geonode:capitanias_de_puerto_519602f9"
      - "geodatosbolivia_planificacion_geobolivia_geonode_capitanias_de_puerto_519602f9"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_capitanias_de_puerto_519602f9/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5495
      sha256: "5e3c4c3b3f1104aaf913ca5af2c22d8e75925210c0d533665ce37583a6aeb51c"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_capitanias_de_puerto_519602f9/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 13333
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_capitanias_de_puerto_519602f9/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19803
      sha256: "c21c4cd973caa75f02098cf67d4af08c9599ec63645e91b8cf13f1b80a7d3291"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_capitanias_de_puerto_519602f9/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_capitanias_de_puerto_519602f9/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_capitanias_de_puerto_519602f9/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.249378, -22.730311, -57.506267, -9.704361]
---

# Capitanías de Puerto del Estado Plurinacional de Bolivia (2016)

Información geoespacial de la distribución de las capitanias de puertos en el territorio nacional que son un lugar natural o artificial mejorado para proveer protección a los barcos que permita el anclaje y atrancamiento con instalaciones para carga y descarga Elaborado y digitalizado en el año 2015 por el Servicio Nacional de Hidrografia Naval y en coordinaciṕn, con la sección de cartografía del Instituto Geográfico Militar – IGM Bolivia.

## Ficha técnica

- **Capa original:** `geonode:capitanias_de_puerto_519602f9`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_capitanias_de_puerto_519602f9`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_capitanias_de_puerto_519602f9)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 41
- **Extensión WGS84:** `[-69.249378, -22.730311, -57.506267, -9.704361]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_capitanias_de_puerto_519602f9/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_capitanias_de_puerto_519602f9) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_capitanias_de_puerto_519602f9`).
[^metadata]: Metadatos de geonode:capitanias_de_puerto_519602f9 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_capitanias_de_puerto_519602f9/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_capitanias_de_puerto_519602f9/datapackage.json`).
