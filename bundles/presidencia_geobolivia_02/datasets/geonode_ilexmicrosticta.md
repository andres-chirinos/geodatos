---
type: "Dataset"
title: "ilexmicrosticta"
description: "Capa vectorial geonode:ilexmicrosticta de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ilexmicrosticta"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ilexmicrosticta)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ilexmicrosticta/metadata.json"
    title: "Metadatos de geonode:ilexmicrosticta en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ilexmicrosticta/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "ilexmicrosticta"
    alt_label:
      - "geonode:ilexmicrosticta"
      - "geodatosbolivia_presidencia_geobolivia_geonode_ilexmicrosticta"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ilexmicrosticta/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 175901
      sha256: "cf9925d1a257ad1f073f84c3356fb696650f57040d58e2b2cbbb8967313ec53d"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ilexmicrosticta/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5162628
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ilexmicrosticta/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 217918
      sha256: "6af4538ecf015e08e94362827661350572e2003ead04dd19980ef59190e1cb9e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ilexmicrosticta/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ilexmicrosticta/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ilexmicrosticta/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-77.816661, -16.941664, -67.224994, -6.258331]
---

# ilexmicrosticta

Capa vectorial geonode:ilexmicrosticta de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:ilexmicrosticta`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_ilexmicrosticta`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ilexmicrosticta)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7272
- **Extensión WGS84:** `[-77.816661, -16.941664, -67.224994, -6.258331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ilexmicrosticta/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ilexmicrosticta) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ilexmicrosticta`).
[^metadata]: Metadatos de geonode:ilexmicrosticta en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ilexmicrosticta/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ilexmicrosticta/datapackage.json`).
