---
type: "Dataset"
title: "cyatheaboliviana"
description: "Capa vectorial geonode:cyatheaboliviana de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cyatheaboliviana"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cyatheaboliviana)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cyatheaboliviana/metadata.json"
    title: "Metadatos de geonode:cyatheaboliviana en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cyatheaboliviana/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "cyatheaboliviana"
    alt_label:
      - "geonode:cyatheaboliviana"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cyatheaboliviana"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cyatheaboliviana/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 59004
      sha256: "68174d59e6a8380c91cc6b7a982b85a066a490264762b2fd002f3b6f0b975e51"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cyatheaboliviana/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1448528
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cyatheaboliviana/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 84526
      sha256: "74e357a0ac66562ac9e61ad7cd2c7830fc1390d5a948fbc0e038012322d7c711"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cyatheaboliviana/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cyatheaboliviana/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cyatheaboliviana/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-71.799994, -17.974998, -64.016661, -12.966664]
---

# cyatheaboliviana

Capa vectorial geonode:cyatheaboliviana de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:cyatheaboliviana`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cyatheaboliviana`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cyatheaboliviana)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1896
- **Extensión WGS84:** `[-71.799994, -17.974998, -64.016661, -12.966664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cyatheaboliviana/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cyatheaboliviana) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cyatheaboliviana`).
[^metadata]: Metadatos de geonode:cyatheaboliviana en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cyatheaboliviana/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cyatheaboliviana/datapackage.json`).
