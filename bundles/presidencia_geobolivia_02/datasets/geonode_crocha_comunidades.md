---
type: "Dataset"
title: "Plan Director Cuenca Río Rocha - Comunidades, Bolivia"
description: "El mapa muestra las 697 comunidades que se hallan en la Cuenca del Río Rocha del Departamento de Cochabamba, datos del Instituto Nacional de Estadística (INE), información del Viceministerio de Recursos Hídricos y Riego, ha mayo del 2017."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crocha_comunidades"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_crocha_comunidades)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_comunidades/metadata.json"
    title: "Metadatos de geonode:crocha_comunidades en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_comunidades/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Rocha - Comunidades, Bolivia"
    alt_label:
      - "geonode:crocha_comunidades"
      - "geodatosbolivia_presidencia_geobolivia_geonode_crocha_comunidades"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crocha_comunidades/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 48504
      sha256: "336e683bab58722dd0beba93e0f8e99a5134d0f6fd36dfde422ae4d23ccf79ef"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crocha_comunidades/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 247168
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crocha_comunidades/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 65372
      sha256: "b0842f869541eb8a9adeac8ac7b8ec8ef29675142d2905355c18cc7554ba348d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_comunidades/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_comunidades/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_comunidades/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.486339, -17.861882, -65.613256, -17.267061]
---

# Plan Director Cuenca Río Rocha - Comunidades, Bolivia

El mapa muestra las 697 comunidades que se hallan en la Cuenca del Río Rocha del Departamento de Cochabamba, datos del Instituto Nacional de Estadística (INE), información del Viceministerio de Recursos Hídricos y Riego, ha mayo del 2017.

## Ficha técnica

- **Capa original:** `geonode:crocha_comunidades`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_crocha_comunidades`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crocha_comunidades)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 697
- **Extensión WGS84:** `[-66.486339, -17.861882, -65.613256, -17.267061]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_comunidades/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_crocha_comunidades) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crocha_comunidades`).
[^metadata]: Metadatos de geonode:crocha_comunidades en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_comunidades/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_comunidades/datapackage.json`).
