---
type: "Dataset"
title: "Pozos Históricos Chiquitania_ Bolivia_ 2020"
description: "El mapa muestra la localización de los pozos históricos que se encuentran en la región de la Chiquitania del oriente boliviano, información obtenida del Viceministerio de Defensa Civil septiembre 2020."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_historico_pozos_chiquitania"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_historico_pozos_chiquitania)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_historico_pozos_chiquitania/metadata.json"
    title: "Metadatos de geonode:historico_pozos_chiquitania en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_historico_pozos_chiquitania/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Pozos Históricos Chiquitania_ Bolivia_ 2020"
    alt_label:
      - "geonode:historico_pozos_chiquitania"
      - "geodatosbolivia_presidencia_geobolivia_geonode_historico_pozos_chiquitania"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_historico_pozos_chiquitania/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 25362
      sha256: "5a54f3821e1b86da7672dbdb323cf39a8799c1852eb0fb0495960e235d2b4494"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_historico_pozos_chiquitania/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 104314
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_historico_pozos_chiquitania/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 45397
      sha256: "2e775ad93af97b3d212105af31e4463fa2da18c37efcb7cbcf20d3262e5499ae"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_historico_pozos_chiquitania/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_historico_pozos_chiquitania/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_historico_pozos_chiquitania/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.95766, -20.26126, -57.75248, -15.13544]
---

# Pozos Históricos Chiquitania_ Bolivia_ 2020

El mapa muestra la localización de los pozos históricos que se encuentran en la región de la Chiquitania del oriente boliviano, información obtenida del Viceministerio de Defensa Civil septiembre 2020.

## Ficha técnica

- **Capa original:** `geonode:historico_pozos_chiquitania`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_historico_pozos_chiquitania`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_historico_pozos_chiquitania)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 224
- **Extensión WGS84:** `[-64.95766, -20.26126, -57.75248, -15.13544]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_historico_pozos_chiquitania/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_historico_pozos_chiquitania) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_historico_pozos_chiquitania`).
[^metadata]: Metadatos de geonode:historico_pozos_chiquitania en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_historico_pozos_chiquitania/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_historico_pozos_chiquitania/datapackage.json`).
