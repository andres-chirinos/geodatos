---
type: "Dataset"
title: "myiotheretesfuscorufus"
description: "Capa vectorial geonode:myiotheretesfuscorufus de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_myiotheretesfuscorufus"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_myiotheretesfuscorufus)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_myiotheretesfuscorufus/metadata.json"
    title: "Metadatos de geonode:myiotheretesfuscorufus en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_myiotheretesfuscorufus/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "myiotheretesfuscorufus"
    alt_label:
      - "geonode:myiotheretesfuscorufus"
      - "geodatosbolivia_presidencia_geobolivia_geonode_myiotheretesfuscorufus"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_myiotheretesfuscorufus/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 125616
      sha256: "ad844296a4e1bac56e096280e1592cd9d6362a236df7f9e24f51f74cb1b5b867"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_myiotheretesfuscorufus/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3085672
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_myiotheretesfuscorufus/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 139036
      sha256: "0bf87213a28239a261d1c758df26f3b6b1593d730d1382eba1924e4a5ff801d2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_myiotheretesfuscorufus/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_myiotheretesfuscorufus/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_myiotheretesfuscorufus/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-76.433328, -17.841664, -64.574994, -9.374997]
---

# myiotheretesfuscorufus

Capa vectorial geonode:myiotheretesfuscorufus de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:myiotheretesfuscorufus`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_myiotheretesfuscorufus`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_myiotheretesfuscorufus)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3552
- **Extensión WGS84:** `[-76.433328, -17.841664, -64.574994, -9.374997]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_myiotheretesfuscorufus/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_myiotheretesfuscorufus) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_myiotheretesfuscorufus`).
[^metadata]: Metadatos de geonode:myiotheretesfuscorufus en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_myiotheretesfuscorufus/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_myiotheretesfuscorufus/datapackage.json`).
