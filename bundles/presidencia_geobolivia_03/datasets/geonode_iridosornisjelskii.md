---
type: "Dataset"
title: "iridosornisjelskii"
description: "Capa vectorial geonode:iridosornisjelskii de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_iridosornisjelskii"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_iridosornisjelskii)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_iridosornisjelskii/metadata.json"
    title: "Metadatos de geonode:iridosornisjelskii en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_iridosornisjelskii/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "iridosornisjelskii"
    alt_label:
      - "geonode:iridosornisjelskii"
      - "geodatosbolivia_presidencia_geobolivia_geonode_iridosornisjelskii"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_iridosornisjelskii/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 64312
      sha256: "dee568f234973519c335444636badc70364027aa603ed37f41867ab1c96c8550"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_iridosornisjelskii/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1672640
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_iridosornisjelskii/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 77904
      sha256: "a9e412be2c8dc569acdcc9fa89a2e3fc5683feb3af9fce0c7d3a77b4bb799883"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_iridosornisjelskii/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_iridosornisjelskii/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_iridosornisjelskii/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-77.741661, -17.374998, -65.499994, -6.649997]
---

# iridosornisjelskii

Capa vectorial geonode:iridosornisjelskii de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:iridosornisjelskii`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_iridosornisjelskii`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_iridosornisjelskii)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1200
- **Extensión WGS84:** `[-77.741661, -17.374998, -65.499994, -6.649997]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_iridosornisjelskii/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_iridosornisjelskii) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_iridosornisjelskii`).
[^metadata]: Metadatos de geonode:iridosornisjelskii en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_iridosornisjelskii/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_iridosornisjelskii/datapackage.json`).
