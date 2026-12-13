---
type: "Dataset"
title: "entomodestesleucotis"
description: "Capa vectorial geonode:entomodestesleucotis de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_entomodestesleucotis"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_entomodestesleucotis)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_entomodestesleucotis/metadata.json"
    title: "Metadatos de geonode:entomodestesleucotis en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_entomodestesleucotis/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "entomodestesleucotis"
    alt_label:
      - "geonode:entomodestesleucotis"
      - "geodatosbolivia_presidencia_geobolivia_geonode_entomodestesleucotis"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_entomodestesleucotis/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 189612
      sha256: "70262501ee3e0e7506cf657fbf8dca050c753c75dbf41c414b677f5bf7badf70"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_entomodestesleucotis/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4799396
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_entomodestesleucotis/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 197943
      sha256: "db7f8190e38b292a9bfad62c6f7a62f98ba839ee170c3bed093ed306ea60f0d2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_entomodestesleucotis/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_entomodestesleucotis/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_entomodestesleucotis/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-78.549995, -18.208331, -63.691661, -5.499997]
---

# entomodestesleucotis

Capa vectorial geonode:entomodestesleucotis de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:entomodestesleucotis`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_entomodestesleucotis`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_entomodestesleucotis)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5336
- **Extensión WGS84:** `[-78.549995, -18.208331, -63.691661, -5.499997]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_entomodestesleucotis/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_entomodestesleucotis) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_entomodestesleucotis`).
[^metadata]: Metadatos de geonode:entomodestesleucotis en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_entomodestesleucotis/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_entomodestesleucotis/datapackage.json`).
