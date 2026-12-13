---
type: "Dataset"
title: "licaniaboliviensis"
description: "Capa vectorial geonode:licaniaboliviensis de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_licaniaboliviensis"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_licaniaboliviensis)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_licaniaboliviensis/metadata.json"
    title: "Metadatos de geonode:licaniaboliviensis en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_licaniaboliviensis/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "licaniaboliviensis"
    alt_label:
      - "geonode:licaniaboliviensis"
      - "geodatosbolivia_presidencia_geobolivia_geonode_licaniaboliviensis"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_licaniaboliviensis/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 14730
      sha256: "bb5b25450d621e33285d3b68ce34761d23217f8fa70941f8e527e55dea952430"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_licaniaboliviensis/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 345490
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_licaniaboliviensis/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 35525
      sha256: "76f66d6799ea18db628eba70346fdc1e542235443f3f93ad8779cbb2e9604567"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_licaniaboliviensis/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_licaniaboliviensis/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_licaniaboliviensis/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-71.408328, -15.858331, -67.816661, -11.808331]
---

# licaniaboliviensis

Capa vectorial geonode:licaniaboliviensis de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:licaniaboliviensis`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_licaniaboliviensis`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_licaniaboliviensis)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 344
- **Extensión WGS84:** `[-71.408328, -15.858331, -67.816661, -11.808331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_licaniaboliviensis/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_licaniaboliviensis) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_licaniaboliviensis`).
[^metadata]: Metadatos de geonode:licaniaboliviensis en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_licaniaboliviensis/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_licaniaboliviensis/datapackage.json`).
