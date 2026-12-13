---
type: "Dataset"
title: "mendonciarobusta"
description: "Capa vectorial geonode:mendonciarobusta de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mendonciarobusta"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mendonciarobusta)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mendonciarobusta/metadata.json"
    title: "Metadatos de geonode:mendonciarobusta en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mendonciarobusta/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "mendonciarobusta"
    alt_label:
      - "geonode:mendonciarobusta"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mendonciarobusta"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mendonciarobusta/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 15024
      sha256: "dab63135103394c7c400b6a23a3d4a99e36009b1e9b298e885a50b8b6cc8c32b"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mendonciarobusta/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 270662
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mendonciarobusta/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 28990
      sha256: "27fce7da6614d05f0e3dc9fe703da6b2f50d12fed76282f5270882ebfc151e05"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mendonciarobusta/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mendonciarobusta/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mendonciarobusta/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-76.699995, -17.508331, -63.941661, -7.966664]
---

# mendonciarobusta

Capa vectorial geonode:mendonciarobusta de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:mendonciarobusta`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mendonciarobusta`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mendonciarobusta)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 184
- **Extensión WGS84:** `[-76.699995, -17.508331, -63.941661, -7.966664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mendonciarobusta/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mendonciarobusta) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mendonciarobusta`).
[^metadata]: Metadatos de geonode:mendonciarobusta en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mendonciarobusta/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mendonciarobusta/datapackage.json`).
