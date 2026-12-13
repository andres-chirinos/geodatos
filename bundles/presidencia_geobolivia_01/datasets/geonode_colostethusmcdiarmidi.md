---
type: "Dataset"
title: "colostethusmcdiarmidi"
description: "Capa vectorial geonode:colostethusmcdiarmidi de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_colostethusmcdiarmidi"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_colostethusmcdiarmidi)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_colostethusmcdiarmidi/metadata.json"
    title: "Metadatos de geonode:colostethusmcdiarmidi en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_colostethusmcdiarmidi/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "colostethusmcdiarmidi"
    alt_label:
      - "geonode:colostethusmcdiarmidi"
      - "geodatosbolivia_presidencia_geobolivia_geonode_colostethusmcdiarmidi"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_colostethusmcdiarmidi/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 35891
      sha256: "cd41c2c99791606efc03f3220bf105899b2dd1c48de452a7e2df13ca2c358924"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_colostethusmcdiarmidi/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 885354
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_colostethusmcdiarmidi/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 65061
      sha256: "c78b02db151548ace005d1cce2c01b42d5e3cf515ffc81fe7365fa60ab5258ea"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_colostethusmcdiarmidi/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_colostethusmcdiarmidi/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_colostethusmcdiarmidi/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.924994, -17.608331, -64.908327, -14.299998]
---

# colostethusmcdiarmidi

Capa vectorial geonode:colostethusmcdiarmidi de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:colostethusmcdiarmidi`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_colostethusmcdiarmidi`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_colostethusmcdiarmidi)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 776
- **Extensión WGS84:** `[-68.924994, -17.608331, -64.908327, -14.299998]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_colostethusmcdiarmidi/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_colostethusmcdiarmidi) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_colostethusmcdiarmidi`).
[^metadata]: Metadatos de geonode:colostethusmcdiarmidi en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_colostethusmcdiarmidi/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_colostethusmcdiarmidi/datapackage.json`).
