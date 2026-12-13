---
type: "Dataset"
title: "Red Vial Fundamental 2024"
description: "Presenta la referencia de cobertura de la Red Vial Fundamental."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_abc_red_vial_fundamental_2024"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_abc_red_vial_fundamental_2024)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_abc_red_vial_fundamental_2024/metadata.json"
    title: "Metadatos de geonode:abc_red_vial_fundamental_2024 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_abc_red_vial_fundamental_2024/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red Vial Fundamental 2024"
    alt_label:
      - "geonode:abc_red_vial_fundamental_2024"
      - "geodatosbolivia_presidencia_geobolivia_geonode_abc_red_vial_fundamental_2024"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_abc_red_vial_fundamental_2024/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8149242
      sha256: "01becbb73d8d25f8d612153ff65eba7127d9dfd723c0267be29abfd99903ec38"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_abc_red_vial_fundamental_2024/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 16257530
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_abc_red_vial_fundamental_2024/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 441257
      sha256: "2c02f91c0f434373ed3585431b778bb8c279e096293b0117987e8d4b6c5de575"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_abc_red_vial_fundamental_2024/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_abc_red_vial_fundamental_2024/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_abc_red_vial_fundamental_2024/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.594864, -22.735425, -57.707988, -10.808227]
---

# Red Vial Fundamental 2024

Presenta la referencia de cobertura de la Red Vial Fundamental.

## Ficha técnica

- **Capa original:** `geonode:abc_red_vial_fundamental_2024`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_abc_red_vial_fundamental_2024`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_abc_red_vial_fundamental_2024)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 316
- **Extensión WGS84:** `[-69.594864, -22.735425, -57.707988, -10.808227]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_abc_red_vial_fundamental_2024/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_abc_red_vial_fundamental_2024) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_abc_red_vial_fundamental_2024`).
[^metadata]: Metadatos de geonode:abc_red_vial_fundamental_2024 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_abc_red_vial_fundamental_2024/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_abc_red_vial_fundamental_2024/datapackage.json`).
