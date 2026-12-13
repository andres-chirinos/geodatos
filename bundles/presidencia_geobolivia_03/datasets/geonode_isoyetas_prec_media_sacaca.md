---
type: "Dataset"
title: "isoyetas_prec_media_sacaca"
description: "Capa vectorial geonode:isoyetas_prec_media_sacaca de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_isoyetas_prec_media_sacaca"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_isoyetas_prec_media_sacaca)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_isoyetas_prec_media_sacaca/metadata.json"
    title: "Metadatos de geonode:isoyetas_prec_media_sacaca en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_isoyetas_prec_media_sacaca/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "isoyetas_prec_media_sacaca"
    alt_label:
      - "geonode:isoyetas_prec_media_sacaca"
      - "geodatosbolivia_presidencia_geobolivia_geonode_isoyetas_prec_media_sacaca"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_isoyetas_prec_media_sacaca/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 109572
      sha256: "00051d1127e3f4065b59eceb10dd5883834f24e072663493c6c5544afc1f3814"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_isoyetas_prec_media_sacaca/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 239548
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_isoyetas_prec_media_sacaca/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 46658
      sha256: "cb2e4f817038f0461346b4e7255e33039265728a64762c6473b1bdb8691d6812"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_isoyetas_prec_media_sacaca/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_isoyetas_prec_media_sacaca/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_isoyetas_prec_media_sacaca/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.567805, -18.467805, -65.932948, -17.714045]
---

# isoyetas_prec_media_sacaca

Capa vectorial geonode:isoyetas_prec_media_sacaca de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:isoyetas_prec_media_sacaca`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_isoyetas_prec_media_sacaca`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_isoyetas_prec_media_sacaca)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 10
- **Extensión WGS84:** `[-66.567805, -18.467805, -65.932948, -17.714045]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_isoyetas_prec_media_sacaca/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_isoyetas_prec_media_sacaca) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_isoyetas_prec_media_sacaca`).
[^metadata]: Metadatos de geonode:isoyetas_prec_media_sacaca en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_isoyetas_prec_media_sacaca/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_isoyetas_prec_media_sacaca/datapackage.json`).
