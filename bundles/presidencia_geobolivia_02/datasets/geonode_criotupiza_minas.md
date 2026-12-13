---
type: "Dataset"
title: "Plan Director Cuenca Río Tupiza - Minas, Bolivia"
description: "Muestra la ubicación y la información relevante de los centros mineros en el marco del Plan Director de la Cuenca del Río Tupiza. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha febrero del 2019."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criotupiza_minas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criotupiza_minas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criotupiza_minas/metadata.json"
    title: "Metadatos de geonode:criotupiza_minas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criotupiza_minas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Tupiza - Minas, Bolivia"
    alt_label:
      - "geonode:criotupiza_minas"
      - "geodatosbolivia_presidencia_geobolivia_geonode_criotupiza_minas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criotupiza_minas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 21291
      sha256: "67c92a361501040e518a21bf0ab4533a6529c4b24ab43e7765052a5cea322a42"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criotupiza_minas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 64777
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criotupiza_minas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 33756
      sha256: "0a22f118ee365a2791ffbb5c5f7f15c2939c7a0fb6d92f1b771d751556f51df2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criotupiza_minas/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criotupiza_minas/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criotupiza_minas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.298506, -21.469714, -65.652211, -21.039173]
---

# Plan Director Cuenca Río Tupiza - Minas, Bolivia

Muestra la ubicación y la información relevante de los centros mineros en el marco del Plan Director de la Cuenca del Río Tupiza. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha febrero del 2019.

## Ficha técnica

- **Capa original:** `geonode:criotupiza_minas`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_criotupiza_minas`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criotupiza_minas)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 69
- **Extensión WGS84:** `[-66.298506, -21.469714, -65.652211, -21.039173]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criotupiza_minas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criotupiza_minas) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criotupiza_minas`).
[^metadata]: Metadatos de geonode:criotupiza_minas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criotupiza_minas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criotupiza_minas/datapackage.json`).
