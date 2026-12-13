---
type: "Dataset"
title: "marcgraviaweberbaueri"
description: "Capa vectorial geonode:marcgraviaweberbaueri de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_marcgraviaweberbaueri"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_marcgraviaweberbaueri)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_marcgraviaweberbaueri/metadata.json"
    title: "Metadatos de geonode:marcgraviaweberbaueri en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_marcgraviaweberbaueri/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "marcgraviaweberbaueri"
    alt_label:
      - "geonode:marcgraviaweberbaueri"
      - "geodatosbolivia_presidencia_geobolivia_geonode_marcgraviaweberbaueri"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_marcgraviaweberbaueri/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 58696
      sha256: "e952d5af5387be61dfb1b0abdee19d203d16618ae9463f481151c8247af0f173"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_marcgraviaweberbaueri/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1468232
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_marcgraviaweberbaueri/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 74758
      sha256: "9f8538e628a090d66cbea1b0e3bf4c12fa8deefc67bf6b213557b53830b37778"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_marcgraviaweberbaueri/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_marcgraviaweberbaueri/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_marcgraviaweberbaueri/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-78.441661, -17.558331, -65.099994, -5.124997]
---

# marcgraviaweberbaueri

Capa vectorial geonode:marcgraviaweberbaueri de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:marcgraviaweberbaueri`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_marcgraviaweberbaueri`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_marcgraviaweberbaueri)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1420
- **Extensión WGS84:** `[-78.441661, -17.558331, -65.099994, -5.124997]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_marcgraviaweberbaueri/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_marcgraviaweberbaueri) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_marcgraviaweberbaueri`).
[^metadata]: Metadatos de geonode:marcgraviaweberbaueri en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_marcgraviaweberbaueri/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_marcgraviaweberbaueri/datapackage.json`).
