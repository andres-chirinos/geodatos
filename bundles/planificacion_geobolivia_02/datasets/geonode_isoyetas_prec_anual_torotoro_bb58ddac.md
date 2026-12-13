---
type: "Dataset"
title: "Isoyetas prec anual torotoro"
description: "Capa geográfica publicada en el catálogo local de GeoBolivia."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_isoyetas_prec_anual_torotoro_bb58ddac"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_isoyetas_prec_anual_torotoro_bb58ddac)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_isoyetas_prec_anual_torotoro_bb58ddac/metadata.json"
    title: "Metadatos de geonode:isoyetas_prec_anual_torotoro_bb58ddac en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_isoyetas_prec_anual_torotoro_bb58ddac/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Isoyetas prec anual torotoro"
    alt_label:
      - "geonode:isoyetas_prec_anual_torotoro_bb58ddac"
      - "geodatosbolivia_planificacion_geobolivia_geonode_isoyetas_prec_anual_torotoro_bb58ddac"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_isoyetas_prec_anual_torotoro_bb58ddac/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 51992
      sha256: "b036d84a0eba86e509fe0bb92d1c954545e501605d76ab296a6934d02001b3ee"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_isoyetas_prec_anual_torotoro_bb58ddac/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 139522
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_isoyetas_prec_anual_torotoro_bb58ddac/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 38207
      sha256: "39960c1628764985316048a992b42749897ea11f6ab6b50b8c30caef97d7ad22"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_isoyetas_prec_anual_torotoro_bb58ddac/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_isoyetas_prec_anual_torotoro_bb58ddac/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_isoyetas_prec_anual_torotoro_bb58ddac/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.997359, -18.477493, -65.307319, -17.929308]
---

# Isoyetas prec anual torotoro

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:isoyetas_prec_anual_torotoro_bb58ddac`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_isoyetas_prec_anual_torotoro_bb58ddac`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_isoyetas_prec_anual_torotoro_bb58ddac)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 15
- **Extensión WGS84:** `[-65.997359, -18.477493, -65.307319, -17.929308]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_isoyetas_prec_anual_torotoro_bb58ddac/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_isoyetas_prec_anual_torotoro_bb58ddac) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_isoyetas_prec_anual_torotoro_bb58ddac`).
[^metadata]: Metadatos de geonode:isoyetas_prec_anual_torotoro_bb58ddac en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_isoyetas_prec_anual_torotoro_bb58ddac/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_isoyetas_prec_anual_torotoro_bb58ddac/datapackage.json`).
