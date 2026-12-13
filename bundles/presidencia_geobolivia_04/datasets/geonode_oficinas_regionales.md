---
type: "Dataset"
title: "oficinas_regionales"
description: "Capa vectorial geonode:oficinas_regionales de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_oficinas_regionales"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_oficinas_regionales)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficinas_regionales/metadata.json"
    title: "Metadatos de geonode:oficinas_regionales en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficinas_regionales/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "oficinas_regionales"
    alt_label:
      - "geonode:oficinas_regionales"
      - "geodatosbolivia_presidencia_geobolivia_geonode_oficinas_regionales"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_oficinas_regionales/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3151
      sha256: "5f905852f9e6f0f326d72721d15b96ab215211a38babcb25d767482946c69bb1"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_oficinas_regionales/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2123
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_oficinas_regionales/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19864
      sha256: "e2806309523bbf39a40dadc96c004bad9328a68b8654e4c0f2122f1471e9826f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficinas_regionales/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficinas_regionales/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficinas_regionales/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.136394, -19.581658, -63.213345, -16.497275]
---

# oficinas_regionales

Capa vectorial geonode:oficinas_regionales de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:oficinas_regionales`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_oficinas_regionales`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_oficinas_regionales)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-68.136394, -19.581658, -63.213345, -16.497275]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficinas_regionales/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_oficinas_regionales) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_oficinas_regionales`).
[^metadata]: Metadatos de geonode:oficinas_regionales en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficinas_regionales/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficinas_regionales/datapackage.json`).
