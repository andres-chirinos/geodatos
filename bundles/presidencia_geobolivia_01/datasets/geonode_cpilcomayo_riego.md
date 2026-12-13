---
type: "Dataset"
title: "Plan Director Cuenca Río Pilcomayo - Riego, Bolivia"
description: "El mapa muestra la localización de los 226 proyectos de Riego en la Cuenca del Río Pilcomayo a escala 1:250.000, ubicado en los departamentos: Oruro, Potosí, Chuquisaca y Tarija, estos proyectos corresponden a: Ampliación, Construcción y Mejoramiento de sistemas de riego, y son parte de los program…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cpilcomayo_riego"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cpilcomayo_riego)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpilcomayo_riego/metadata.json"
    title: "Metadatos de geonode:cpilcomayo_riego en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpilcomayo_riego/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pilcomayo - Riego, Bolivia"
    alt_label:
      - "geonode:cpilcomayo_riego"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cpilcomayo_riego"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cpilcomayo_riego/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 28866
      sha256: "33252a763e830f1552beb5728823fe949631e061980a8d1ad03a9d28ffbb9bc4"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cpilcomayo_riego/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 123849
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cpilcomayo_riego/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 51534
      sha256: "fead46bb90596d94c4510f7ae33887a4af565b6e2e622fe1ecb9ced31c9de518"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpilcomayo_riego/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpilcomayo_riego/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpilcomayo_riego/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.530761, -22.046229, -63.336781, -18.803887]
---

# Plan Director Cuenca Río Pilcomayo - Riego, Bolivia

El mapa muestra la localización de los 226 proyectos de Riego en la Cuenca del Río Pilcomayo a escala 1:250.000, ubicado en los departamentos: Oruro, Potosí, Chuquisaca y Tarija, estos proyectos corresponden a: Ampliación, Construcción y Mejoramiento de sistemas de riego, y son parte de los programas: Mi Agua I,II, III. Dato del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2016

## Ficha técnica

- **Capa original:** `geonode:cpilcomayo_riego`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cpilcomayo_riego`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cpilcomayo_riego)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 226
- **Extensión WGS84:** `[-66.530761, -22.046229, -63.336781, -18.803887]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpilcomayo_riego/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cpilcomayo_riego) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cpilcomayo_riego`).
[^metadata]: Metadatos de geonode:cpilcomayo_riego en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpilcomayo_riego/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpilcomayo_riego/datapackage.json`).
