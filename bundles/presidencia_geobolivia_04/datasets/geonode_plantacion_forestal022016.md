---
type: "Dataset"
title: "Plantaciones Forestales Bolivia - ABT_ 2016"
description: "El mapa contiene las plantaciones forestales que son superficies arboladas que se han obtenido de forma artificial, mediante plantación o siembra. Los arboles pueden ser nativos o introducidos y pueden tener el objetivo de la producción maderera o no maderera o el suministro de servicios de los eco…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_plantacion_forestal022016"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_plantacion_forestal022016)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plantacion_forestal022016/metadata.json"
    title: "Metadatos de geonode:plantacion_forestal022016 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plantacion_forestal022016/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plantaciones Forestales Bolivia - ABT_ 2016"
    alt_label:
      - "geonode:plantacion_forestal022016"
      - "geodatosbolivia_presidencia_geobolivia_geonode_plantacion_forestal022016"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_plantacion_forestal022016/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 496311
      sha256: "426179dc80f05f6e400094ca2a5713f38a0c0573dd9d80f7ab4ebe0a943207c6"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_plantacion_forestal022016/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2059364
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_plantacion_forestal022016/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 77406
      sha256: "8d6dada872aac7efe314b4769fca163336653c5f6da2822b79ccda54ad11aa01"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plantacion_forestal022016/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plantacion_forestal022016/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plantacion_forestal022016/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-72.485397, -22.440248, -58.854825, -15.242314]
---

# Plantaciones Forestales Bolivia - ABT_ 2016

El mapa contiene las plantaciones forestales que son superficies arboladas que se han obtenido de forma artificial, mediante plantación o siembra. Los arboles pueden ser nativos o introducidos y pueden tener el objetivo de la producción maderera o no maderera o el suministro de servicios de los ecosistemas.

## Ficha técnica

- **Capa original:** `geonode:plantacion_forestal022016`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_plantacion_forestal022016`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_plantacion_forestal022016)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2573
- **Extensión WGS84:** `[-72.485397, -22.440248, -58.854825, -15.242314]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plantacion_forestal022016/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_plantacion_forestal022016) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_plantacion_forestal022016`).
[^metadata]: Metadatos de geonode:plantacion_forestal022016 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plantacion_forestal022016/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plantacion_forestal022016/datapackage.json`).
