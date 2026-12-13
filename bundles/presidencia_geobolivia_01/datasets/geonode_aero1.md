---
type: "Dataset"
title: "Mapa de aeropuertos de Bolivia_ 2008"
description: "El mapa presenta información de la distribución de los aeropuertos de Bolivia. Localizando puntos o terminales terrestres donde el transporte aéreo inicia sus funciones en territorio nacional. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_aero1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_aero1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aero1/metadata.json"
    title: "Metadatos de geonode:aero1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aero1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de aeropuertos de Bolivia_ 2008"
    alt_label:
      - "geonode:aero1"
      - "geodatosbolivia_presidencia_geobolivia_geonode_aero1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_aero1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4114
      sha256: "8352f8fb90190be23736e0212617cf2d0559bdbcf9b9d52b5af2f2bd17e0dbde"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_aero1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7929
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_aero1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21100
      sha256: "cc321bb484e17edb3ee6e803c93c074c99fd10a612e262c36852c8648ed30011"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aero1/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aero1/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aero1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.403313, -22.697704, -57.845006, -10.823137]
---

# Mapa de aeropuertos de Bolivia_ 2008

El mapa presenta información de la distribución de los aeropuertos de Bolivia. Localizando puntos o terminales terrestres donde el transporte aéreo inicia sus funciones en territorio nacional. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo

## Ficha técnica

- **Capa original:** `geonode:aero1`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_aero1`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_aero1)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 33
- **Extensión WGS84:** `[-69.403313, -22.697704, -57.845006, -10.823137]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aero1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_aero1) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_aero1`).
[^metadata]: Metadatos de geonode:aero1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aero1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aero1/datapackage.json`).
