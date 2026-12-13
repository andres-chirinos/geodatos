---
type: "Dataset"
title: "rhagomyslongilingua"
description: "Capa vectorial geonode:rhagomyslongilingua de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_rhagomyslongilingua"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_rhagomyslongilingua)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rhagomyslongilingua/metadata.json"
    title: "Metadatos de geonode:rhagomyslongilingua en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rhagomyslongilingua/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "rhagomyslongilingua"
    alt_label:
      - "geonode:rhagomyslongilingua"
      - "geodatosbolivia_presidencia_geobolivia_geonode_rhagomyslongilingua"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_rhagomyslongilingua/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11067
      sha256: "c835410fe3952a41301bc7bb1e8357eab2cc2f9e0a559c8583feda64fceffdb7"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_rhagomyslongilingua/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 227794
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_rhagomyslongilingua/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 27535
      sha256: "e5ed5ae12022481897e382cd570d4369a83d2a82e24cdef9f0a8f77c704bb82f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rhagomyslongilingua/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rhagomyslongilingua/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rhagomyslongilingua/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-71.949994, -16.499998, -67.416661, -12.299998]
---

# rhagomyslongilingua

Capa vectorial geonode:rhagomyslongilingua de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:rhagomyslongilingua`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_rhagomyslongilingua`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_rhagomyslongilingua)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 152
- **Extensión WGS84:** `[-71.949994, -16.499998, -67.416661, -12.299998]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rhagomyslongilingua/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_rhagomyslongilingua) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_rhagomyslongilingua`).
[^metadata]: Metadatos de geonode:rhagomyslongilingua en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rhagomyslongilingua/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rhagomyslongilingua/datapackage.json`).
