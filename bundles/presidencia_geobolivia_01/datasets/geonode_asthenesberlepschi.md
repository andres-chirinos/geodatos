---
type: "Dataset"
title: "asthenesberlepschi"
description: "Capa vectorial geonode:asthenesberlepschi de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_asthenesberlepschi"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_asthenesberlepschi)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asthenesberlepschi/metadata.json"
    title: "Metadatos de geonode:asthenesberlepschi en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asthenesberlepschi/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "asthenesberlepschi"
    alt_label:
      - "geonode:asthenesberlepschi"
      - "geodatosbolivia_presidencia_geobolivia_geonode_asthenesberlepschi"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_asthenesberlepschi/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3410
      sha256: "796b328fa600285a345e14dd4798645a8b86e90d3d5a3ecc638e19a9a36a6b01"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_asthenesberlepschi/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 14704
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_asthenesberlepschi/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22057
      sha256: "a047ec874038885db6e1e9cbc2ee9bb6c5422ffbdf2f768706aa95f4fcdc3717"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asthenesberlepschi/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asthenesberlepschi/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asthenesberlepschi/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.766661, -15.908331, -68.574994, -15.483331]
---

# asthenesberlepschi

Capa vectorial geonode:asthenesberlepschi de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:asthenesberlepschi`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_asthenesberlepschi`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_asthenesberlepschi)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-68.766661, -15.908331, -68.574994, -15.483331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asthenesberlepschi/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_asthenesberlepschi) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_asthenesberlepschi`).
[^metadata]: Metadatos de geonode:asthenesberlepschi en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asthenesberlepschi/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asthenesberlepschi/datapackage.json`).
