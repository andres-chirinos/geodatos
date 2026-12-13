---
type: "Dataset"
title: "bufojustinianoi"
description: "Capa vectorial geonode:bufojustinianoi de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bufojustinianoi"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_bufojustinianoi)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bufojustinianoi/metadata.json"
    title: "Metadatos de geonode:bufojustinianoi en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bufojustinianoi/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "bufojustinianoi"
    alt_label:
      - "geonode:bufojustinianoi"
      - "geodatosbolivia_presidencia_geobolivia_geonode_bufojustinianoi"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_bufojustinianoi/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 27818
      sha256: "2758c4b116757eb8ac884aa80fa8c5cfaf9ebb83e840c86a01c4197112c8b63c"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_bufojustinianoi/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 662410
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_bufojustinianoi/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 51218
      sha256: "b14e60233a9ffcba456fc6110ed94d6aafbddbf2f71f8bb314e1aba192341c90"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bufojustinianoi/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bufojustinianoi/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bufojustinianoi/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.858327, -18.124998, -63.449994, -16.899998]
---

# bufojustinianoi

Capa vectorial geonode:bufojustinianoi de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:bufojustinianoi`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_bufojustinianoi`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bufojustinianoi)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 760
- **Extensión WGS84:** `[-65.858327, -18.124998, -63.449994, -16.899998]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bufojustinianoi/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_bufojustinianoi) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bufojustinianoi`).
[^metadata]: Metadatos de geonode:bufojustinianoi en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bufojustinianoi/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bufojustinianoi/datapackage.json`).
