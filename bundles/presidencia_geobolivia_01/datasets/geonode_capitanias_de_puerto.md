---
type: "Dataset"
title: "Capitanías de Puerto del Estado Plurinacional de Bolivia_ 2016"
description: "Este mapa presenta la distribución de las capitanias de puertos en el territorio nacional que son un lugar natural o artificial mejorado para proveer protección a los barcos que permita el anclaje y atrancamiento con instalaciones para carga y descarga Elaborado y digitalizado en el año 2015 por el…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_capitanias_de_puerto"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_capitanias_de_puerto)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_capitanias_de_puerto/metadata.json"
    title: "Metadatos de geonode:capitanias_de_puerto en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_capitanias_de_puerto/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Capitanías de Puerto del Estado Plurinacional de Bolivia_ 2016"
    alt_label:
      - "geonode:capitanias_de_puerto"
      - "geodatosbolivia_presidencia_geobolivia_geonode_capitanias_de_puerto"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_capitanias_de_puerto/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5436
      sha256: "acc973692b23427517f7687c89df1b9c9d8979b5bd7bfa6e9f2678946e62a7e6"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_capitanias_de_puerto/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 12768
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_capitanias_de_puerto/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19803
      sha256: "c21c4cd973caa75f02098cf67d4af08c9599ec63645e91b8cf13f1b80a7d3291"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_capitanias_de_puerto/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_capitanias_de_puerto/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_capitanias_de_puerto/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.249378, -22.730311, -57.506267, -9.704361]
---

# Capitanías de Puerto del Estado Plurinacional de Bolivia_ 2016

Este mapa presenta la distribución de las capitanias de puertos en el territorio nacional que son un lugar natural o artificial mejorado para proveer protección a los barcos que permita el anclaje y atrancamiento con instalaciones para carga y descarga Elaborado y digitalizado en el año 2015 por el Servicio Nacional de Hidrografia Naval y en coordinaciṕn, con la sección de cartografía del Instituto Geográfico Militar – IGM Bolivia.

## Ficha técnica

- **Capa original:** `geonode:capitanias_de_puerto`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_capitanias_de_puerto`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_capitanias_de_puerto)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 41
- **Extensión WGS84:** `[-69.249378, -22.730311, -57.506267, -9.704361]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_capitanias_de_puerto/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_capitanias_de_puerto) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_capitanias_de_puerto`).
[^metadata]: Metadatos de geonode:capitanias_de_puerto en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_capitanias_de_puerto/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_capitanias_de_puerto/datapackage.json`).
