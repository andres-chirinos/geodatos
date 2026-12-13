---
type: "Dataset"
title: "phyllonastescarrascoicola"
description: "Capa vectorial geonode:phyllonastescarrascoicola de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_phyllonastescarrascoicola"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_phyllonastescarrascoicola)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phyllonastescarrascoicola/metadata.json"
    title: "Metadatos de geonode:phyllonastescarrascoicola en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phyllonastescarrascoicola/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "phyllonastescarrascoicola"
    alt_label:
      - "geonode:phyllonastescarrascoicola"
      - "geodatosbolivia_presidencia_geobolivia_geonode_phyllonastescarrascoicola"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_phyllonastescarrascoicola/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12694
      sha256: "38c4bfa1da8bdad4a547fceba0b4586f61a87ad0b9163d435c87283d47edfff4"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_phyllonastescarrascoicola/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 232798
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_phyllonastescarrascoicola/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 32799
      sha256: "a37edc9728aee1d2bade2c3bfead8155d20de0f78709f831472027a50ffa4260"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phyllonastescarrascoicola/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phyllonastescarrascoicola/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phyllonastescarrascoicola/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.883327, -17.833331, -64.616661, -16.908331]
---

# phyllonastescarrascoicola

Capa vectorial geonode:phyllonastescarrascoicola de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:phyllonastescarrascoicola`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_phyllonastescarrascoicola`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_phyllonastescarrascoicola)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 388
- **Extensión WGS84:** `[-65.883327, -17.833331, -64.616661, -16.908331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phyllonastescarrascoicola/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_phyllonastescarrascoicola) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_phyllonastescarrascoicola`).
[^metadata]: Metadatos de geonode:phyllonastescarrascoicola en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phyllonastescarrascoicola/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phyllonastescarrascoicola/datapackage.json`).
