---
type: "Dataset"
title: "isoyetas_prec_anual_torotoro"
description: "Capa vectorial geonode:isoyetas_prec_anual_torotoro de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_isoyetas_prec_anual_torotoro"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_isoyetas_prec_anual_torotoro)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_isoyetas_prec_anual_torotoro/metadata.json"
    title: "Metadatos de geonode:isoyetas_prec_anual_torotoro en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_isoyetas_prec_anual_torotoro/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "isoyetas_prec_anual_torotoro"
    alt_label:
      - "geonode:isoyetas_prec_anual_torotoro"
      - "geodatosbolivia_presidencia_geobolivia_geonode_isoyetas_prec_anual_torotoro"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_isoyetas_prec_anual_torotoro/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 64093
      sha256: "01ecdfcca85b1c195da8919aa29bf3d37db73ab56729321692e07d3bb989163b"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_isoyetas_prec_anual_torotoro/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 139321
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_isoyetas_prec_anual_torotoro/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 38207
      sha256: "39960c1628764985316048a992b42749897ea11f6ab6b50b8c30caef97d7ad22"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_isoyetas_prec_anual_torotoro/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_isoyetas_prec_anual_torotoro/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_isoyetas_prec_anual_torotoro/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.997359, -18.477493, -65.307319, -17.929308]
---

# isoyetas_prec_anual_torotoro

Capa vectorial geonode:isoyetas_prec_anual_torotoro de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:isoyetas_prec_anual_torotoro`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_isoyetas_prec_anual_torotoro`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_isoyetas_prec_anual_torotoro)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 15
- **Extensión WGS84:** `[-65.997359, -18.477493, -65.307319, -17.929308]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_isoyetas_prec_anual_torotoro/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_isoyetas_prec_anual_torotoro) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_isoyetas_prec_anual_torotoro`).
[^metadata]: Metadatos de geonode:isoyetas_prec_anual_torotoro en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_isoyetas_prec_anual_torotoro/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_isoyetas_prec_anual_torotoro/datapackage.json`).
