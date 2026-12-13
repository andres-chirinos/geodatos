---
type: "Dataset"
title: "exposicion_fisica_huayllamarca"
description: "Capa vectorial geonode:exposicion_fisica_huayllamarca de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_exposicion_fisica_huayllamarca"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_exposicion_fisica_huayllamarca)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_exposicion_fisica_huayllamarca/metadata.json"
    title: "Metadatos de geonode:exposicion_fisica_huayllamarca en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_exposicion_fisica_huayllamarca/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "exposicion_fisica_huayllamarca"
    alt_label:
      - "geonode:exposicion_fisica_huayllamarca"
      - "geodatosbolivia_presidencia_geobolivia_geonode_exposicion_fisica_huayllamarca"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_exposicion_fisica_huayllamarca/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 295438
      sha256: "8a6e330d6ef1cf814fe628c8db1549ad2a062e48541bc7732713904dd46a218e"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_exposicion_fisica_huayllamarca/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 979727
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_exposicion_fisica_huayllamarca/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 155969
      sha256: "ff5f267018c32a958ee173cab0eccebd9b41047dfcf6c84be3e073e49fb0766d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_exposicion_fisica_huayllamarca/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_exposicion_fisica_huayllamarca/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_exposicion_fisica_huayllamarca/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.05525, -18.084202, -67.584991, -17.723827]
---

# exposicion_fisica_huayllamarca

Capa vectorial geonode:exposicion_fisica_huayllamarca de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:exposicion_fisica_huayllamarca`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_exposicion_fisica_huayllamarca`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_exposicion_fisica_huayllamarca)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 339
- **Extensión WGS84:** `[-68.05525, -18.084202, -67.584991, -17.723827]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_exposicion_fisica_huayllamarca/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_exposicion_fisica_huayllamarca) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_exposicion_fisica_huayllamarca`).
[^metadata]: Metadatos de geonode:exposicion_fisica_huayllamarca en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_exposicion_fisica_huayllamarca/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_exposicion_fisica_huayllamarca/datapackage.json`).
