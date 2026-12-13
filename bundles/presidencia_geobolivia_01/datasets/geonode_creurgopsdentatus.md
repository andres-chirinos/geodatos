---
type: "Dataset"
title: "creurgopsdentatus"
description: "Capa vectorial geonode:creurgopsdentatus de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_creurgopsdentatus"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_creurgopsdentatus)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_creurgopsdentatus/metadata.json"
    title: "Metadatos de geonode:creurgopsdentatus en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_creurgopsdentatus/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "creurgopsdentatus"
    alt_label:
      - "geonode:creurgopsdentatus"
      - "geodatosbolivia_presidencia_geobolivia_geonode_creurgopsdentatus"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_creurgopsdentatus/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 88053
      sha256: "b110fffe9e153a0570706d8d87559486c64e93260a048005cce0e30e06befa02"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_creurgopsdentatus/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2208712
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_creurgopsdentatus/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 119553
      sha256: "e0e0dea5db4e884e6bc76eb77bb1278df87fa07133e4400571d53e00dbbac1d1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_creurgopsdentatus/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_creurgopsdentatus/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_creurgopsdentatus/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-73.833328, -17.449998, -65.166661, -11.924997]
---

# creurgopsdentatus

Capa vectorial geonode:creurgopsdentatus de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:creurgopsdentatus`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_creurgopsdentatus`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_creurgopsdentatus)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2348
- **Extensión WGS84:** `[-73.833328, -17.449998, -65.166661, -11.924997]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_creurgopsdentatus/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_creurgopsdentatus) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_creurgopsdentatus`).
[^metadata]: Metadatos de geonode:creurgopsdentatus en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_creurgopsdentatus/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_creurgopsdentatus/datapackage.json`).
