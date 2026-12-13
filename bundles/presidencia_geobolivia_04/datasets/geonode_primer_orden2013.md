---
type: "Dataset"
title: "primer_orden2013"
description: "Capa vectorial geonode:primer_orden2013 de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_primer_orden2013"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_primer_orden2013)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_primer_orden2013/metadata.json"
    title: "Metadatos de geonode:primer_orden2013 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_primer_orden2013/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "primer_orden2013"
    alt_label:
      - "geonode:primer_orden2013"
      - "geodatosbolivia_presidencia_geobolivia_geonode_primer_orden2013"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_primer_orden2013/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 38471
      sha256: "21ae2b1b0c6b179de2ff41b2dea4f01977b93daf4c64bd4f5f5bcc4b2e97030f"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_primer_orden2013/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 120534
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_primer_orden2013/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 42579
      sha256: "3bf06ed213e939d9532e4152f3f2a424f3cab3f39dd99df44d7df845f5e82ef7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_primer_orden2013/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_primer_orden2013/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_primer_orden2013/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.446262, -22.762409, -57.799155, -10.82152]
---

# primer_orden2013

Capa vectorial geonode:primer_orden2013 de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:primer_orden2013`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_primer_orden2013`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_primer_orden2013)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 447
- **Extensión WGS84:** `[-69.446262, -22.762409, -57.799155, -10.82152]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_primer_orden2013/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_primer_orden2013) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_primer_orden2013`).
[^metadata]: Metadatos de geonode:primer_orden2013 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_primer_orden2013/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_primer_orden2013/datapackage.json`).
