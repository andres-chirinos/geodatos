---
type: "Dataset"
title: "ilexhippocrateoides"
description: "Capa vectorial geonode:ilexhippocrateoides de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ilexhippocrateoides"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ilexhippocrateoides)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ilexhippocrateoides/metadata.json"
    title: "Metadatos de geonode:ilexhippocrateoides en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ilexhippocrateoides/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "ilexhippocrateoides"
    alt_label:
      - "geonode:ilexhippocrateoides"
      - "geodatosbolivia_presidencia_geobolivia_geonode_ilexhippocrateoides"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ilexhippocrateoides/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 298118
      sha256: "825410a39d7ef391d99fe975ce3fb12b10655abcfa8e8aad17195e10ca1d6d78"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ilexhippocrateoides/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8998439
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ilexhippocrateoides/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 526520
      sha256: "3427a9f5ed8588cdfb4ff6e37dfd6048a1180512bded33fb105ed23d1cf2bd24"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ilexhippocrateoides/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ilexhippocrateoides/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ilexhippocrateoides/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-79.616661, -16.733331, -67.183327, -4.53333]
---

# ilexhippocrateoides

Capa vectorial geonode:ilexhippocrateoides de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:ilexhippocrateoides`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_ilexhippocrateoides`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ilexhippocrateoides)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 12160
- **Extensión WGS84:** `[-79.616661, -16.733331, -67.183327, -4.53333]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ilexhippocrateoides/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ilexhippocrateoides) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ilexhippocrateoides`).
[^metadata]: Metadatos de geonode:ilexhippocrateoides en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ilexhippocrateoides/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ilexhippocrateoides/datapackage.json`).
