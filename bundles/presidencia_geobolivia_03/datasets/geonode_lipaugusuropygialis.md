---
type: "Dataset"
title: "lipaugusuropygialis"
description: "Capa vectorial geonode:lipaugusuropygialis de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lipaugusuropygialis"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lipaugusuropygialis)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lipaugusuropygialis/metadata.json"
    title: "Metadatos de geonode:lipaugusuropygialis en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lipaugusuropygialis/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "lipaugusuropygialis"
    alt_label:
      - "geonode:lipaugusuropygialis"
      - "geodatosbolivia_presidencia_geobolivia_geonode_lipaugusuropygialis"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lipaugusuropygialis/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 29111
      sha256: "e39ffac1aba65003c7980131556c597e7cc9a16fd17befee673111038f27594c"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lipaugusuropygialis/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 691858
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lipaugusuropygialis/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 49304
      sha256: "53e26a32a5d36d8e06a0e13451495f976291c0d61af5d6ca98760fb2b2eed583"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lipaugusuropygialis/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lipaugusuropygialis/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lipaugusuropygialis/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-72.291661, -17.308331, -65.424994, -12.141664]
---

# lipaugusuropygialis

Capa vectorial geonode:lipaugusuropygialis de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:lipaugusuropygialis`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_lipaugusuropygialis`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lipaugusuropygialis)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 632
- **Extensión WGS84:** `[-72.291661, -17.308331, -65.424994, -12.141664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lipaugusuropygialis/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lipaugusuropygialis) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lipaugusuropygialis`).
[^metadata]: Metadatos de geonode:lipaugusuropygialis en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lipaugusuropygialis/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lipaugusuropygialis/datapackage.json`).
