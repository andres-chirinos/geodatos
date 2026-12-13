---
type: "Dataset"
title: "aphelandragoodspeedii"
description: "Capa vectorial geonode:aphelandragoodspeedii de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_aphelandragoodspeedii"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_aphelandragoodspeedii)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aphelandragoodspeedii/metadata.json"
    title: "Metadatos de geonode:aphelandragoodspeedii en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aphelandragoodspeedii/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "aphelandragoodspeedii"
    alt_label:
      - "geonode:aphelandragoodspeedii"
      - "geodatosbolivia_presidencia_geobolivia_geonode_aphelandragoodspeedii"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_aphelandragoodspeedii/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 58913
      sha256: "acb6692df6f0c19966404381ad5ee0796813672617dbdd9d36103134a836fdb7"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_aphelandragoodspeedii/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1580994
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_aphelandragoodspeedii/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 75285
      sha256: "f36c26dd909479998a281113bf427d296cc6ea0cf0af6ed588f3b74863b71b98"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aphelandragoodspeedii/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aphelandragoodspeedii/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aphelandragoodspeedii/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-76.508328, -14.341664, -68.566661, -3.099997]
---

# aphelandragoodspeedii

Capa vectorial geonode:aphelandragoodspeedii de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:aphelandragoodspeedii`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_aphelandragoodspeedii`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_aphelandragoodspeedii)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 968
- **Extensión WGS84:** `[-76.508328, -14.341664, -68.566661, -3.099997]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aphelandragoodspeedii/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_aphelandragoodspeedii) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_aphelandragoodspeedii`).
[^metadata]: Metadatos de geonode:aphelandragoodspeedii en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aphelandragoodspeedii/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aphelandragoodspeedii/datapackage.json`).
