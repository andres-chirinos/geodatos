---
type: "Dataset"
title: "Plan Director Cuenca Río Rocha - Riego, Bolivia"
description: "El mapa muestra la localización de los 140 proyectos de Riego en la Cuenca del Río Rocha del departamento de Cochabamba, los tipos de proyecto son: Microriego y Riego, con la ampliación. construcción y mejoramiento de sistemas de riego, son parte de los programas: Mi Agua I, II, III, Mi Riego, PROA…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crocha_riego"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_crocha_riego)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_riego/metadata.json"
    title: "Metadatos de geonode:crocha_riego en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_riego/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Rocha - Riego, Bolivia"
    alt_label:
      - "geonode:crocha_riego"
      - "geodatosbolivia_presidencia_geobolivia_geonode_crocha_riego"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crocha_riego/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 19134
      sha256: "b9c878ba0d41188912eca16d7cdbca95073433796dc6b857ee63e06b3d4386f8"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crocha_riego/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 78539
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crocha_riego/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 34974
      sha256: "4a395d07ddebf91a97cd905d771fa01cc0688abfe7a0e5465887acbd6ac0c00d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_riego/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_riego/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_riego/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.36314, -17.827367, -65.659185, -17.311465]
---

# Plan Director Cuenca Río Rocha - Riego, Bolivia

El mapa muestra la localización de los 140 proyectos de Riego en la Cuenca del Río Rocha del departamento de Cochabamba, los tipos de proyecto son: Microriego y Riego, con la ampliación. construcción y mejoramiento de sistemas de riego, son parte de los programas: Mi Agua I, II, III, Mi Riego, PROAR y PRONAREC. Dato del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2016, escala 1:250.000.

## Ficha técnica

- **Capa original:** `geonode:crocha_riego`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_crocha_riego`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crocha_riego)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 140
- **Extensión WGS84:** `[-66.36314, -17.827367, -65.659185, -17.311465]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_riego/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_crocha_riego) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crocha_riego`).
[^metadata]: Metadatos de geonode:crocha_riego en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_riego/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_riego/datapackage.json`).
