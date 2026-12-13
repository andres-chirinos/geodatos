---
type: "Dataset"
title: "Plan Director Cuenca Río Rocha - Concesiones Mineras (Pertenencia)_ Bolivia 2017"
description: "El mapa muestra la localización de las 39 concesiones mineras (pertenencias), que se hallan en la Cuenca del Río Rocha del departamento de Cochabamba, la pertenencia minera es la unidad de medida de las concesiones mineras. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha ma…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crocha_mineria_pertenencia"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_crocha_mineria_pertenencia)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_mineria_pertenencia/metadata.json"
    title: "Metadatos de geonode:crocha_mineria_pertenencia en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_mineria_pertenencia/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Rocha - Concesiones Mineras (Pertenencia)_ Bolivia 2017"
    alt_label:
      - "geonode:crocha_mineria_pertenencia"
      - "geodatosbolivia_presidencia_geobolivia_geonode_crocha_mineria_pertenencia"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crocha_mineria_pertenencia/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 19844
      sha256: "a8c9e5bf6eb02ef828f873c4cbb653f30c1fcdde0807e3809ddb962b2d769a7e"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crocha_mineria_pertenencia/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 41945
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crocha_mineria_pertenencia/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 30203
      sha256: "29f1cff279c776ff9e69458ca5de6e70ec522953cd5327f80553c33dc6fb3a77"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_mineria_pertenencia/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_mineria_pertenencia/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_mineria_pertenencia/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.408623, -17.71811, -65.747185, -17.314273]
---

# Plan Director Cuenca Río Rocha - Concesiones Mineras (Pertenencia)_ Bolivia 2017

El mapa muestra la localización de las 39 concesiones mineras (pertenencias), que se hallan en la Cuenca del Río Rocha del departamento de Cochabamba, la pertenencia minera es la unidad de medida de las concesiones mineras. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha mayo del 2017.

## Ficha técnica

- **Capa original:** `geonode:crocha_mineria_pertenencia`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_crocha_mineria_pertenencia`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crocha_mineria_pertenencia)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 39
- **Extensión WGS84:** `[-66.408623, -17.71811, -65.747185, -17.314273]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_mineria_pertenencia/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_crocha_mineria_pertenencia) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crocha_mineria_pertenencia`).
[^metadata]: Metadatos de geonode:crocha_mineria_pertenencia en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_mineria_pertenencia/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_mineria_pertenencia/datapackage.json`).
