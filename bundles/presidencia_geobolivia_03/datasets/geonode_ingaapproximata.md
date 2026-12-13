---
type: "Dataset"
title: "ingaapproximata"
description: "Capa vectorial geonode:ingaapproximata de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ingaapproximata"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ingaapproximata)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingaapproximata/metadata.json"
    title: "Metadatos de geonode:ingaapproximata en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingaapproximata/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "ingaapproximata"
    alt_label:
      - "geonode:ingaapproximata"
      - "geodatosbolivia_presidencia_geobolivia_geonode_ingaapproximata"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ingaapproximata/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 81797
      sha256: "cc2c23e5ee4ba3625243ba86a28c477b1f0bd7c1faef2d4b7d113f4742ffc2df"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ingaapproximata/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2133592
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ingaapproximata/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 112175
      sha256: "60d48ea3121222ab0fd386a1c1571296cb056f092026c9c1c3b8d836d7654317"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingaapproximata/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingaapproximata/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingaapproximata/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.074994, -18.908331, -63.466661, -14.208331]
---

# ingaapproximata

Capa vectorial geonode:ingaapproximata de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:ingaapproximata`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_ingaapproximata`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ingaapproximata)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3380
- **Extensión WGS84:** `[-69.074994, -18.908331, -63.466661, -14.208331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingaapproximata/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ingaapproximata) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ingaapproximata`).
[^metadata]: Metadatos de geonode:ingaapproximata en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingaapproximata/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingaapproximata/datapackage.json`).
