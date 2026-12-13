---
type: "Dataset"
title: "restaurantes_2025_td"
description: "Capa vectorial geonode:restaurantes_2025_td de GeoBolivia en Presidencia archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_restaurantes_2025_td"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_restaurantes_2025_td)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_restaurantes_2025_td/metadata.json"
    title: "Metadatos de geonode:restaurantes_2025_td en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_restaurantes_2025_td/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "restaurantes_2025_td"
    alt_label:
      - "geonode:restaurantes_2025_td"
      - "geodatosbolivia_presidencia_geobolivia_geonode_restaurantes_2025_td"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_restaurantes_2025_td/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 183801
      sha256: "fe7d9024c1fa96463b69f0957ba77981c18b8b3cf4db09472d5f7d5cd5c11856"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_restaurantes_2025_td/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2309065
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_restaurantes_2025_td/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_restaurantes_2025_td/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_restaurantes_2025_td/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.445, -22.264, -57.71, -10.837]
---

# restaurantes_2025_td

Capa vectorial geonode:restaurantes_2025_td de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:restaurantes_2025_td`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_restaurantes_2025_td`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_restaurantes_2025_td)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5770
- **Extensión WGS84:** `[-69.445, -22.264, -57.71, -10.837]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_restaurantes_2025_td/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_restaurantes_2025_td) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_restaurantes_2025_td`).
[^metadata]: Metadatos de geonode:restaurantes_2025_td en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_restaurantes_2025_td/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_restaurantes_2025_td/datapackage.json`).
