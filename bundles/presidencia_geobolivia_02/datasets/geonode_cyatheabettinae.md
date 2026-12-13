---
type: "Dataset"
title: "cyatheabettinae"
description: "Capa vectorial geonode:cyatheabettinae de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cyatheabettinae"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cyatheabettinae)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cyatheabettinae/metadata.json"
    title: "Metadatos de geonode:cyatheabettinae en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cyatheabettinae/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "cyatheabettinae"
    alt_label:
      - "geonode:cyatheabettinae"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cyatheabettinae"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cyatheabettinae/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4257
      sha256: "cdafb5ec56e6024c6f69dbd8ef348daf7add30eac333ef16bfc68579d6bd9b6b"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cyatheabettinae/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 44128
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cyatheabettinae/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26512
      sha256: "20ca7cc8dcf5eaab4bb7cd529ee8486f6ccaa70ddf53c79079d86f5bd940ff03"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cyatheabettinae/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cyatheabettinae/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cyatheabettinae/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.108328, -14.699998, -68.749994, -14.316664]
---

# cyatheabettinae

Capa vectorial geonode:cyatheabettinae de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:cyatheabettinae`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cyatheabettinae`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cyatheabettinae)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 40
- **Extensión WGS84:** `[-69.108328, -14.699998, -68.749994, -14.316664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cyatheabettinae/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cyatheabettinae) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cyatheabettinae`).
[^metadata]: Metadatos de geonode:cyatheabettinae en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cyatheabettinae/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cyatheabettinae/datapackage.json`).
