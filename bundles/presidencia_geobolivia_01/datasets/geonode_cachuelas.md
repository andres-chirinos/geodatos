---
type: "Dataset"
title: "Cachuelas del Estado Plurinacional de Bolivia, 2016"
description: "Este mapa presenta la distribución de las Cachuelas en los principales afluentes del territorio nacional. Son obstáculos que se encuentran en diferentes lugares de los rios perfudicando la navegación de un sector a otro, elaborado y digitalizado por Servicio Nacional de Hidrografia Naval, Instituto…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cachuelas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cachuelas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cachuelas/metadata.json"
    title: "Metadatos de geonode:cachuelas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cachuelas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cachuelas del Estado Plurinacional de Bolivia, 2016"
    alt_label:
      - "geonode:cachuelas"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cachuelas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cachuelas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4196
      sha256: "45cbdc1aae8358955fb562af7b22fb55dc6080ab7a0ead327eb80dac10530848"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cachuelas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8618
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cachuelas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19354
      sha256: "aac7a91dfb800c33724def54ba5a146f4c94d849577eb251280f5115375b8e7c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cachuelas/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cachuelas/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cachuelas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.683931, -14.342025, -62.913834, -9.962108]
---

# Cachuelas del Estado Plurinacional de Bolivia, 2016

Este mapa presenta la distribución de las Cachuelas en los principales afluentes del territorio nacional.  Son obstáculos que se encuentran en diferentes lugares de los rios perfudicando la navegación de un sector a otro, elaborado y digitalizado por Servicio Nacional de Hidrografia Naval,  Instituto Geográfico Militar – IGM Bolivia, información actualizada.

## Ficha técnica

- **Capa original:** `geonode:cachuelas`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cachuelas`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cachuelas)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 42
- **Extensión WGS84:** `[-67.683931, -14.342025, -62.913834, -9.962108]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cachuelas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cachuelas) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cachuelas`).
[^metadata]: Metadatos de geonode:cachuelas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cachuelas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cachuelas/datapackage.json`).
