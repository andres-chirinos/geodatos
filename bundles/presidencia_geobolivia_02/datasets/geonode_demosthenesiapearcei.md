---
type: "Dataset"
title: "demosthenesiapearcei"
description: "Capa vectorial geonode:demosthenesiapearcei de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_demosthenesiapearcei"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_demosthenesiapearcei)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_demosthenesiapearcei/metadata.json"
    title: "Metadatos de geonode:demosthenesiapearcei en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_demosthenesiapearcei/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "demosthenesiapearcei"
    alt_label:
      - "geonode:demosthenesiapearcei"
      - "geodatosbolivia_presidencia_geobolivia_geonode_demosthenesiapearcei"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_demosthenesiapearcei/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 92778
      sha256: "a847e7689cf751eeb5171983586e37636900f5a584647a809fabe42f28459d8a"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_demosthenesiapearcei/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2733536
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_demosthenesiapearcei/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 159486
      sha256: "758d425a8c5c5689ab628de4bfafacf3ebb7ea0c31c4f4fe26983756a7a21151"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_demosthenesiapearcei/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_demosthenesiapearcei/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_demosthenesiapearcei/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.866661, -17.808331, -64.633327, -15.083331]
---

# demosthenesiapearcei

Capa vectorial geonode:demosthenesiapearcei de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:demosthenesiapearcei`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_demosthenesiapearcei`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_demosthenesiapearcei)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4048
- **Extensión WGS84:** `[-68.866661, -17.808331, -64.633327, -15.083331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_demosthenesiapearcei/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_demosthenesiapearcei) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_demosthenesiapearcei`).
[^metadata]: Metadatos de geonode:demosthenesiapearcei en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_demosthenesiapearcei/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_demosthenesiapearcei/datapackage.json`).
