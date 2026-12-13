---
type: "Dataset"
title: "cyanolycaviridicyanus"
description: "Capa vectorial geonode:cyanolycaviridicyanus de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cyanolycaviridicyanus"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cyanolycaviridicyanus)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cyanolycaviridicyanus/metadata.json"
    title: "Metadatos de geonode:cyanolycaviridicyanus en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cyanolycaviridicyanus/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "cyanolycaviridicyanus"
    alt_label:
      - "geonode:cyanolycaviridicyanus"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cyanolycaviridicyanus"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cyanolycaviridicyanus/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 185285
      sha256: "a5e2426f528e49963e91e9beb541caad9a51445983903fde148900a00961a446"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cyanolycaviridicyanus/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4573900
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cyanolycaviridicyanus/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 187210
      sha256: "7463b94807c3b68699fca4e34975502522dab7626f0ddb39751f32a2979a5be6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cyanolycaviridicyanus/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cyanolycaviridicyanus/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cyanolycaviridicyanus/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-78.558328, -18.008331, -64.024994, -5.374997]
---

# cyanolycaviridicyanus

Capa vectorial geonode:cyanolycaviridicyanus de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:cyanolycaviridicyanus`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cyanolycaviridicyanus`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cyanolycaviridicyanus)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5168
- **Extensión WGS84:** `[-78.558328, -18.008331, -64.024994, -5.374997]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cyanolycaviridicyanus/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cyanolycaviridicyanus) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cyanolycaviridicyanus`).
[^metadata]: Metadatos de geonode:cyanolycaviridicyanus en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cyanolycaviridicyanus/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cyanolycaviridicyanus/datapackage.json`).
