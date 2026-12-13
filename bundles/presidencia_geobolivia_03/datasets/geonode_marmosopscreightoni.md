---
type: "Dataset"
title: "marmosopscreightoni"
description: "Capa vectorial geonode:marmosopscreightoni de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_marmosopscreightoni"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_marmosopscreightoni)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_marmosopscreightoni/metadata.json"
    title: "Metadatos de geonode:marmosopscreightoni en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_marmosopscreightoni/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "marmosopscreightoni"
    alt_label:
      - "geonode:marmosopscreightoni"
      - "geodatosbolivia_presidencia_geobolivia_geonode_marmosopscreightoni"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_marmosopscreightoni/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 65671
      sha256: "87fa5035d00cdad30ac9cd88d3eb41bcc3b2d17cf3af159e96a8c55280d72b8e"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_marmosopscreightoni/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1320088
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_marmosopscreightoni/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 71852
      sha256: "f3fe924f543f279774df9f8474586ea7ac0718cef671ddd9c621c4c7963703f9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_marmosopscreightoni/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_marmosopscreightoni/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_marmosopscreightoni/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-73.658328, -17.633331, -64.708327, -12.349998]
---

# marmosopscreightoni

Capa vectorial geonode:marmosopscreightoni de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:marmosopscreightoni`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_marmosopscreightoni`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_marmosopscreightoni)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2380
- **Extensión WGS84:** `[-73.658328, -17.633331, -64.708327, -12.349998]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_marmosopscreightoni/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_marmosopscreightoni) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_marmosopscreightoni`).
[^metadata]: Metadatos de geonode:marmosopscreightoni en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_marmosopscreightoni/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_marmosopscreightoni/datapackage.json`).
