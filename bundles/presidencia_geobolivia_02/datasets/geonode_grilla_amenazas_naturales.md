---
type: "Dataset"
title: "grilla_amenazas_naturales"
description: "Capa vectorial geonode:grilla_amenazas_naturales de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_grilla_amenazas_naturales"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_grilla_amenazas_naturales)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_grilla_amenazas_naturales/metadata.json"
    title: "Metadatos de geonode:grilla_amenazas_naturales en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_grilla_amenazas_naturales/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "grilla_amenazas_naturales"
    alt_label:
      - "geonode:grilla_amenazas_naturales"
      - "geodatosbolivia_presidencia_geobolivia_geonode_grilla_amenazas_naturales"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_grilla_amenazas_naturales/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1646559
      sha256: "beef0aafc4526b1ec6b923c378939ea2a791ff99158cca28acf8f949412ee0e6"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_grilla_amenazas_naturales/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 13490404
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_grilla_amenazas_naturales/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 912648
      sha256: "0ad7bde40f0554fe1daeb7b7e35520934b55c069ed0299386867d7bd26f95605"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_grilla_amenazas_naturales/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_grilla_amenazas_naturales/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_grilla_amenazas_naturales/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.424592, -16.711592, -67.92786, -16.428983]
---

# grilla_amenazas_naturales

Capa vectorial geonode:grilla_amenazas_naturales de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:grilla_amenazas_naturales`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_grilla_amenazas_naturales`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_grilla_amenazas_naturales)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 32430
- **Extensión WGS84:** `[-68.424592, -16.711592, -67.92786, -16.428983]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_grilla_amenazas_naturales/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_grilla_amenazas_naturales) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_grilla_amenazas_naturales`).
[^metadata]: Metadatos de geonode:grilla_amenazas_naturales en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_grilla_amenazas_naturales/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_grilla_amenazas_naturales/datapackage.json`).
