---
type: "Dataset"
title: "Jurisdicciones Operativas de la ABT_ Bolivia"
description: "El mapa muestra las jurisdicciones operativas de la Autoridad de Fiscalización y Control Social de Bosques y Tierra (ABT), que se encuentran en el territorio nacional, información proporcionada de la ABT."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_jurisdicciones_operativas_abt"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_jurisdicciones_operativas_abt)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_jurisdicciones_operativas_abt/metadata.json"
    title: "Metadatos de geonode:jurisdicciones_operativas_abt en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_jurisdicciones_operativas_abt/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Jurisdicciones Operativas de la ABT_ Bolivia"
    alt_label:
      - "geonode:jurisdicciones_operativas_abt"
      - "geodatosbolivia_presidencia_geobolivia_geonode_jurisdicciones_operativas_abt"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_jurisdicciones_operativas_abt/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3301811
      sha256: "1d6a5c6520d6f4c491aa2f3be934bcc5b94629cc413013be873209ae8b6202ff"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_jurisdicciones_operativas_abt/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7663748
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_jurisdicciones_operativas_abt/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 515659
      sha256: "54b2c1bcb2c368668ec9aecc88764ce5f2a14d812c0c07ad0f716594793f3215"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_jurisdicciones_operativas_abt/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_jurisdicciones_operativas_abt/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_jurisdicciones_operativas_abt/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Jurisdicciones Operativas de la ABT_ Bolivia

El mapa muestra las jurisdicciones operativas de la Autoridad de Fiscalización y Control Social de Bosques y Tierra (ABT), que se encuentran en el territorio nacional, información proporcionada de la ABT.

## Ficha técnica

- **Capa original:** `geonode:jurisdicciones_operativas_abt`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_jurisdicciones_operativas_abt`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_jurisdicciones_operativas_abt)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 33
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_jurisdicciones_operativas_abt/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_jurisdicciones_operativas_abt) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_jurisdicciones_operativas_abt`).
[^metadata]: Metadatos de geonode:jurisdicciones_operativas_abt en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_jurisdicciones_operativas_abt/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_jurisdicciones_operativas_abt/datapackage.json`).
