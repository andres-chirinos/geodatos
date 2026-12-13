---
type: "Dataset"
title: "ctn_pilcomayo"
description: "Capa vectorial geonode:ctn_pilcomayo de GeoBolivia en Presidencia archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ctn_pilcomayo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ctn_pilcomayo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ctn_pilcomayo/metadata.json"
    title: "Metadatos de geonode:ctn_pilcomayo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ctn_pilcomayo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "ctn_pilcomayo"
    alt_label:
      - "geonode:ctn_pilcomayo"
      - "geodatosbolivia_presidencia_geobolivia_geonode_ctn_pilcomayo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ctn_pilcomayo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1070683
      sha256: "bb34d6a784dd35a6cc091f2110a9e765234fa51476b983d92365248ae2692f1f"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ctn_pilcomayo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2160440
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ctn_pilcomayo/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ctn_pilcomayo/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ctn_pilcomayo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.006318, -26.053112, -57.149308, -18.701649]
---

# ctn_pilcomayo

Capa vectorial geonode:ctn_pilcomayo de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:ctn_pilcomayo`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_ctn_pilcomayo`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ctn_pilcomayo)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-67.006318, -26.053112, -57.149308, -18.701649]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ctn_pilcomayo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ctn_pilcomayo) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ctn_pilcomayo`).
[^metadata]: Metadatos de geonode:ctn_pilcomayo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ctn_pilcomayo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ctn_pilcomayo/datapackage.json`).
