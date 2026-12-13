---
type: "Dataset"
title: "mimosawilliamsii"
description: "Capa vectorial geonode:mimosawilliamsii de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mimosawilliamsii"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mimosawilliamsii)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mimosawilliamsii/metadata.json"
    title: "Metadatos de geonode:mimosawilliamsii en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mimosawilliamsii/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "mimosawilliamsii"
    alt_label:
      - "geonode:mimosawilliamsii"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mimosawilliamsii"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mimosawilliamsii/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2142
      sha256: "a7953a6e029694e530d34d075d71441659b5a4cce8ffac2e5ae4bc02ab0b3d5f"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mimosawilliamsii/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1576
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mimosawilliamsii/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 16975
      sha256: "97e00a9ca8cc175ee69c3ff1c9e10046adcf9a9513f22a939ea982a5d2bb5e5e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mimosawilliamsii/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mimosawilliamsii/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mimosawilliamsii/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.566661, -14.424998, -67.549994, -14.408331]
---

# mimosawilliamsii

Capa vectorial geonode:mimosawilliamsii de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:mimosawilliamsii`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mimosawilliamsii`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mimosawilliamsii)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-67.566661, -14.424998, -67.549994, -14.408331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mimosawilliamsii/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mimosawilliamsii) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mimosawilliamsii`).
[^metadata]: Metadatos de geonode:mimosawilliamsii en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mimosawilliamsii/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mimosawilliamsii/datapackage.json`).
