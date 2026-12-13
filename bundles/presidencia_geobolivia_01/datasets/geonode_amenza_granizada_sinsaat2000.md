---
type: "Dataset"
title: "amenza_granizada_sinsaat2000"
description: "Capa vectorial geonode:amenza_granizada_sinsaat2000 de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_amenza_granizada_sinsaat2000"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_amenza_granizada_sinsaat2000)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenza_granizada_sinsaat2000/metadata.json"
    title: "Metadatos de geonode:amenza_granizada_sinsaat2000 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenza_granizada_sinsaat2000/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "amenza_granizada_sinsaat2000"
    alt_label:
      - "geonode:amenza_granizada_sinsaat2000"
      - "geodatosbolivia_presidencia_geobolivia_geonode_amenza_granizada_sinsaat2000"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_amenza_granizada_sinsaat2000/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 191553
      sha256: "cc9fa088f993ae33324b31f92d8b9e912b394aee028709e06ed768245cb014c5"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_amenza_granizada_sinsaat2000/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 354234
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_amenza_granizada_sinsaat2000/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 69110
      sha256: "6f55a72bf937dd1bff02deb5004ddf0610d3ea4c698954d296217df1685224d1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenza_granizada_sinsaat2000/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenza_granizada_sinsaat2000/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenza_granizada_sinsaat2000/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.643395, -22.904244, -57.452465, -9.672104]
---

# amenza_granizada_sinsaat2000

Capa vectorial geonode:amenza_granizada_sinsaat2000 de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:amenza_granizada_sinsaat2000`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_amenza_granizada_sinsaat2000`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_amenza_granizada_sinsaat2000)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-69.643395, -22.904244, -57.452465, -9.672104]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenza_granizada_sinsaat2000/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_amenza_granizada_sinsaat2000) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_amenza_granizada_sinsaat2000`).
[^metadata]: Metadatos de geonode:amenza_granizada_sinsaat2000 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenza_granizada_sinsaat2000/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenza_granizada_sinsaat2000/datapackage.json`).
