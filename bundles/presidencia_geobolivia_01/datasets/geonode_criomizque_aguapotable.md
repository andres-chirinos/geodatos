---
type: "Dataset"
title: "Plan Director Cuenca Río Mizque - Agua Potable_ Bolivia"
description: "Muestra la georreferenciación y la información relevante de los Proyectos de Agua Potable situados en el área del Plan Director de la Cuenca del Río Mizque de tipos de agua potable y saneamiento, información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2016."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criomizque_aguapotable"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criomizque_aguapotable)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_aguapotable/metadata.json"
    title: "Metadatos de geonode:criomizque_aguapotable en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_aguapotable/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Mizque - Agua Potable_ Bolivia"
    alt_label:
      - "geonode:criomizque_aguapotable"
      - "geodatosbolivia_presidencia_geobolivia_geonode_criomizque_aguapotable"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criomizque_aguapotable/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7268
      sha256: "b968c88db55ae20cbdd57942c430a21a6d36c89b9c6a0aa41bc83c8343e778d6"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criomizque_aguapotable/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 13803
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criomizque_aguapotable/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26799
      sha256: "6462ac497adcfb564ad595aeadea309140822e6a679107c8eeab766187d9066a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_aguapotable/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_aguapotable/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_aguapotable/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.669939, -18.722517, -64.190845, -17.512974]
---

# Plan Director Cuenca Río Mizque - Agua Potable_ Bolivia

Muestra la georreferenciación y la información relevante de los Proyectos de Agua Potable situados en el área del Plan Director de la Cuenca del Río Mizque de tipos de agua potable y saneamiento, información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2016.

## Ficha técnica

- **Capa original:** `geonode:criomizque_aguapotable`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_criomizque_aguapotable`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criomizque_aguapotable)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 26
- **Extensión WGS84:** `[-65.669939, -18.722517, -64.190845, -17.512974]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_aguapotable/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criomizque_aguapotable) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criomizque_aguapotable`).
[^metadata]: Metadatos de geonode:criomizque_aguapotable en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_aguapotable/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_aguapotable/datapackage.json`).
