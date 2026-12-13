---
type: "Dataset"
title: "cinclodesaricomae"
description: "Capa vectorial geonode:cinclodesaricomae de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cinclodesaricomae"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cinclodesaricomae)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cinclodesaricomae/metadata.json"
    title: "Metadatos de geonode:cinclodesaricomae en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cinclodesaricomae/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "cinclodesaricomae"
    alt_label:
      - "geonode:cinclodesaricomae"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cinclodesaricomae"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cinclodesaricomae/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 17482
      sha256: "2e6231cdeab1df4ece8dc07bdc3dc79209cca021326d03f7b0c79b7cf3d687a8"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cinclodesaricomae/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 389090
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cinclodesaricomae/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 34215
      sha256: "cda859b4ab087ec1d091aeaf4db696ecdb101e13962deb0e9a0a5564f8bffacb"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cinclodesaricomae/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cinclodesaricomae/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cinclodesaricomae/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-73.008328, -16.416664, -67.766661, -12.758331]
---

# cinclodesaricomae

Capa vectorial geonode:cinclodesaricomae de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:cinclodesaricomae`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cinclodesaricomae`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cinclodesaricomae)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 332
- **Extensión WGS84:** `[-73.008328, -16.416664, -67.766661, -12.758331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cinclodesaricomae/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cinclodesaricomae) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cinclodesaricomae`).
[^metadata]: Metadatos de geonode:cinclodesaricomae en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cinclodesaricomae/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cinclodesaricomae/datapackage.json`).
