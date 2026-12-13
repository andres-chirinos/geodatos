---
type: "Dataset"
title: "siphocampylussubcordatus"
description: "Capa vectorial geonode:siphocampylussubcordatus de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_siphocampylussubcordatus"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_siphocampylussubcordatus)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_siphocampylussubcordatus/metadata.json"
    title: "Metadatos de geonode:siphocampylussubcordatus en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_siphocampylussubcordatus/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "siphocampylussubcordatus"
    alt_label:
      - "geonode:siphocampylussubcordatus"
      - "geodatosbolivia_presidencia_geobolivia_geonode_siphocampylussubcordatus"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_siphocampylussubcordatus/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3300
      sha256: "a79bfc7570ffe56492d0ac4b3597f209deb246ceb1787a47bb382a05667cf83a"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_siphocampylussubcordatus/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7368
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_siphocampylussubcordatus/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18413
      sha256: "6dd8d5e9f486897c90c34660d51d3436a71fd61dce2364c816c5b4b4d238de5f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_siphocampylussubcordatus/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_siphocampylussubcordatus/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_siphocampylussubcordatus/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.466661, -15.324998, -68.174994, -14.633331]
---

# siphocampylussubcordatus

Capa vectorial geonode:siphocampylussubcordatus de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:siphocampylussubcordatus`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_siphocampylussubcordatus`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_siphocampylussubcordatus)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-68.466661, -15.324998, -68.174994, -14.633331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_siphocampylussubcordatus/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_siphocampylussubcordatus) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_siphocampylussubcordatus`).
[^metadata]: Metadatos de geonode:siphocampylussubcordatus en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_siphocampylussubcordatus/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_siphocampylussubcordatus/datapackage.json`).
