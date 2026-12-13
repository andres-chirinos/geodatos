---
type: "Dataset"
title: "justiciamiguelli"
description: "Capa vectorial geonode:justiciamiguelli de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_justiciamiguelli"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_justiciamiguelli)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciamiguelli/metadata.json"
    title: "Metadatos de geonode:justiciamiguelli en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciamiguelli/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "justiciamiguelli"
    alt_label:
      - "geonode:justiciamiguelli"
      - "geodatosbolivia_presidencia_geobolivia_geonode_justiciamiguelli"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_justiciamiguelli/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 45880
      sha256: "c73b0f71979fca1d9df8848c266ef6c5b9119aea1843b96e3d3adc694a85f004"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_justiciamiguelli/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1307472
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_justiciamiguelli/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 97704
      sha256: "4f4f4586dfb1a94686fd6e0c3db9be0909c16f1010673c088e45dfaf5c7c8985"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciamiguelli/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciamiguelli/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciamiguelli/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.566661, -16.441664, -66.433327, -14.541664]
---

# justiciamiguelli

Capa vectorial geonode:justiciamiguelli de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:justiciamiguelli`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_justiciamiguelli`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_justiciamiguelli)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1188
- **Extensión WGS84:** `[-68.566661, -16.441664, -66.433327, -14.541664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciamiguelli/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_justiciamiguelli) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_justiciamiguelli`).
[^metadata]: Metadatos de geonode:justiciamiguelli en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciamiguelli/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciamiguelli/datapackage.json`).
