---
type: "Dataset"
title: "hemitriccusspodiops"
description: "Capa vectorial geonode:hemitriccusspodiops de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_hemitriccusspodiops"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_hemitriccusspodiops)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hemitriccusspodiops/metadata.json"
    title: "Metadatos de geonode:hemitriccusspodiops en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hemitriccusspodiops/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "hemitriccusspodiops"
    alt_label:
      - "geonode:hemitriccusspodiops"
      - "geodatosbolivia_presidencia_geobolivia_geonode_hemitriccusspodiops"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_hemitriccusspodiops/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 81295
      sha256: "5422e9cc4c4200bcfd6890e6f270aa8bcc0635480b861bbd0479c08e164d463b"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_hemitriccusspodiops/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2066020
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_hemitriccusspodiops/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 106983
      sha256: "849618e46ff005a6b97b402391e230340fa3b95c4eb16cc2b9fa9e321b60b279"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hemitriccusspodiops/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hemitriccusspodiops/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hemitriccusspodiops/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.691661, -17.908331, -64.099994, -13.541664]
---

# hemitriccusspodiops

Capa vectorial geonode:hemitriccusspodiops de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:hemitriccusspodiops`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_hemitriccusspodiops`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_hemitriccusspodiops)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2320
- **Extensión WGS84:** `[-69.691661, -17.908331, -64.099994, -13.541664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hemitriccusspodiops/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_hemitriccusspodiops) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_hemitriccusspodiops`).
[^metadata]: Metadatos de geonode:hemitriccusspodiops en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hemitriccusspodiops/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hemitriccusspodiops/datapackage.json`).
