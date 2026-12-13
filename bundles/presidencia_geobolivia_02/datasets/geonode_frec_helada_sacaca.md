---
type: "Dataset"
title: "frec_helada_sacaca"
description: "Capa vectorial geonode:frec_helada_sacaca de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_frec_helada_sacaca"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_frec_helada_sacaca)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_frec_helada_sacaca/metadata.json"
    title: "Metadatos de geonode:frec_helada_sacaca en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_frec_helada_sacaca/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "frec_helada_sacaca"
    alt_label:
      - "geonode:frec_helada_sacaca"
      - "geodatosbolivia_presidencia_geobolivia_geonode_frec_helada_sacaca"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_frec_helada_sacaca/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 52503
      sha256: "b2f23faa07781b05cd59470d51f1f0b5410996fe518bf4cac1bfa70678575fe1"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_frec_helada_sacaca/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 108935
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_frec_helada_sacaca/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 41767
      sha256: "93df462753906f668f69ff741315e3eaac46df1023a32134349a0b491d663ad1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_frec_helada_sacaca/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_frec_helada_sacaca/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_frec_helada_sacaca/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.555554, -18.432591, -66.143423, -17.918176]
---

# frec_helada_sacaca

Capa vectorial geonode:frec_helada_sacaca de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:frec_helada_sacaca`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_frec_helada_sacaca`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_frec_helada_sacaca)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 12
- **Extensión WGS84:** `[-66.555554, -18.432591, -66.143423, -17.918176]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_frec_helada_sacaca/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_frec_helada_sacaca) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_frec_helada_sacaca`).
[^metadata]: Metadatos de geonode:frec_helada_sacaca en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_frec_helada_sacaca/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_frec_helada_sacaca/datapackage.json`).
