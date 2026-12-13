---
type: "Dataset"
title: "Frec helada torotoro"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_frec_helada_torotoro_6eac50ba"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_frec_helada_torotoro_6eac50ba)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_frec_helada_torotoro_6eac50ba/metadata.json"
    title: "Metadatos de geonode:frec_helada_torotoro_6eac50ba en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_frec_helada_torotoro_6eac50ba/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Frec helada torotoro"
    alt_label:
      - "geonode:frec_helada_torotoro_6eac50ba"
      - "geodatosbolivia_planificacion_geobolivia_geonode_frec_helada_torotoro_6eac50ba"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_frec_helada_torotoro_6eac50ba/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 39610
      sha256: "f3e24b6b748c6833b1f4eda4eb522b298929095bb8b942398b56180be4f948bd"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_frec_helada_torotoro_6eac50ba/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 103463
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_frec_helada_torotoro_6eac50ba/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 30576
      sha256: "b85953eb0d2f6363789981410b1fd421965397926abbdb3d18631bae69fc084f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_frec_helada_torotoro_6eac50ba/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_frec_helada_torotoro_6eac50ba/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_frec_helada_torotoro_6eac50ba/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.997674, -18.478438, -65.310186, -17.937867]
---

# Frec helada torotoro

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:frec_helada_torotoro_6eac50ba`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_frec_helada_torotoro_6eac50ba`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_frec_helada_torotoro_6eac50ba)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 11
- **Extensión WGS84:** `[-65.997674, -18.478438, -65.310186, -17.937867]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_frec_helada_torotoro_6eac50ba/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_frec_helada_torotoro_6eac50ba) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_frec_helada_torotoro_6eac50ba`).
[^metadata]: Metadatos de geonode:frec_helada_torotoro_6eac50ba en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_frec_helada_torotoro_6eac50ba/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_frec_helada_torotoro_6eac50ba/datapackage.json`).
