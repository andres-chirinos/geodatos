---
type: "Dataset"
title: "Uso principal de la tierra por comunidad_ 2001"
description: "Uso principal de la tierra por comunidad en base a los datos simplificados del Mapa de Cobertura y Uso Actual de la Tierra (COBUSO 2010), del Viceministerio de Tierras (Rico y Poma Calle, 2010). Creado por el Centro para el Desarrollo y el Medio Ambiente de la Universidad de Berna (Suiza) en el mar…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cob_categorias"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cob_categorias)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cob_categorias/metadata.json"
    title: "Metadatos de geonode:cob_categorias en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cob_categorias/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Uso principal de la tierra por comunidad_ 2001"
    alt_label:
      - "geonode:cob_categorias"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cob_categorias"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cob_categorias/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10584654
      sha256: "aedef7bed11721681a4a3e148ae5bb6095ae7b42f4957eb3399ef1a3404c681a"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cob_categorias/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 35710759
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cob_categorias/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 6340271
      sha256: "d14c7428713cfa60018338280970bbb4376ba51c09734e747bf753391786cc0c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cob_categorias/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cob_categorias/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cob_categorias/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.642911, -22.903357, -57.454844, -9.669519]
---

# Uso principal de la tierra por comunidad_ 2001

Uso principal de la tierra por comunidad en base a los datos simplificados del Mapa de Cobertura y Uso Actual de la Tierra (COBUSO 2010), del Viceministerio de Tierras (Rico y Poma Calle, 2010). Creado por el Centro para el Desarrollo y el Medio Ambiente de la Universidad de Berna (Suiza) en el marco de una consultoría para el Programa Nacional BioCulturas, apoyado por la Agencia Suiza para el Desarrollo y la Cooperación COSUDE.

## Ficha técnica

- **Capa original:** `geonode:cob_categorias`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cob_categorias`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cob_categorias)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14459
- **Extensión WGS84:** `[-69.642911, -22.903357, -57.454844, -9.669519]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cob_categorias/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cob_categorias) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cob_categorias`).
[^metadata]: Metadatos de geonode:cob_categorias en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cob_categorias/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cob_categorias/datapackage.json`).
