---
type: "Dataset"
title: "justiciamonopleurantha"
description: "Capa vectorial geonode:justiciamonopleurantha de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_justiciamonopleurantha"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_justiciamonopleurantha)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciamonopleurantha/metadata.json"
    title: "Metadatos de geonode:justiciamonopleurantha en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciamonopleurantha/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "justiciamonopleurantha"
    alt_label:
      - "geonode:justiciamonopleurantha"
      - "geodatosbolivia_presidencia_geobolivia_geonode_justiciamonopleurantha"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_justiciamonopleurantha/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 91732
      sha256: "43629ac212abe45f2656b10014e1729b665c3602db043c94ec5103867e77ddb3"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_justiciamonopleurantha/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2560572
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_justiciamonopleurantha/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 143601
      sha256: "d64e0af0576a75cf66b5d0a881228f8389c3e25f6f6676b8495dddb05201bb4e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciamonopleurantha/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciamonopleurantha/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciamonopleurantha/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.524994, -16.691664, -66.049994, -13.691664]
---

# justiciamonopleurantha

Capa vectorial geonode:justiciamonopleurantha de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:justiciamonopleurantha`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_justiciamonopleurantha`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_justiciamonopleurantha)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2832
- **Extensión WGS84:** `[-69.524994, -16.691664, -66.049994, -13.691664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciamonopleurantha/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_justiciamonopleurantha) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_justiciamonopleurantha`).
[^metadata]: Metadatos de geonode:justiciamonopleurantha en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciamonopleurantha/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciamonopleurantha/datapackage.json`).
