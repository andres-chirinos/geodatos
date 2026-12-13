---
type: "Dataset"
title: "lim_mun_bol"
description: "No abstract provided"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lim_mun_bol"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lim_mun_bol)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lim_mun_bol/metadata.json"
    title: "Metadatos de geonode:lim_mun_bol en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lim_mun_bol/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "lim_mun_bol"
    alt_label:
      - "geonode:lim_mun_bol"
      - "geodatosbolivia_presidencia_geobolivia_geonode_lim_mun_bol"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lim_mun_bol/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1588246
      sha256: "6e1abb14c0c358a2209c6f844621122b488434cde6703f5a52b3455428938521"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lim_mun_bol/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3754547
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lim_mun_bol/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lim_mun_bol/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lim_mun_bol/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -20.961256, -65.916861, -14.496355]
---

# lim_mun_bol

No abstract provided

## Ficha técnica

- **Capa original:** `geonode:lim_mun_bol`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_lim_mun_bol`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lim_mun_bol)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 91
- **Extensión WGS84:** `[-69.644931, -20.961256, -65.916861, -14.496355]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lim_mun_bol/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lim_mun_bol) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lim_mun_bol`).
[^metadata]: Metadatos de geonode:lim_mun_bol en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lim_mun_bol/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lim_mun_bol/datapackage.json`).
