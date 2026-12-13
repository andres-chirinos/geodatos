---
type: "Dataset"
title: "Plan Director Cuenca Río Tupiza - Fisiografía, Bolivia"
description: "El mapa muestra la ubicación y la información relevante de la fisiografía de la cuenca, compuesta por; montañas, serranías, colinas y valles, conforman su paisaje. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha febrero del 2019."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criotupiza_fisiografia"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criotupiza_fisiografia)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criotupiza_fisiografia/metadata.json"
    title: "Metadatos de geonode:criotupiza_fisiografia en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criotupiza_fisiografia/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Tupiza - Fisiografía, Bolivia"
    alt_label:
      - "geonode:criotupiza_fisiografia"
      - "geodatosbolivia_presidencia_geobolivia_geonode_criotupiza_fisiografia"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criotupiza_fisiografia/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1232991
      sha256: "c7a6286ad457acf81684678b453401e3c7376e85a09f86e35d03747513e957b9"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criotupiza_fisiografia/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3191232
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criotupiza_fisiografia/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 185743
      sha256: "c1bb125bf8652e5f73e603ee718864e9dba1c335a8e29dc258b11a2ff9e0275d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criotupiza_fisiografia/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criotupiza_fisiografia/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criotupiza_fisiografia/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.320485, -21.51837, -65.656302, -21.061699]
---

# Plan Director Cuenca Río Tupiza - Fisiografía, Bolivia

El mapa muestra la ubicación y la información relevante de la fisiografía de la cuenca, compuesta por; montañas, serranías, colinas y valles, conforman su paisaje. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha febrero del 2019.

## Ficha técnica

- **Capa original:** `geonode:criotupiza_fisiografia`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_criotupiza_fisiografia`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criotupiza_fisiografia)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 63
- **Extensión WGS84:** `[-66.320485, -21.51837, -65.656302, -21.061699]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criotupiza_fisiografia/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criotupiza_fisiografia) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criotupiza_fisiografia`).
[^metadata]: Metadatos de geonode:criotupiza_fisiografia en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criotupiza_fisiografia/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criotupiza_fisiografia/datapackage.json`).
