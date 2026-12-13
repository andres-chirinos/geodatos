---
type: "Dataset"
title: "Centros Mineros de Bolivia"
description: "En el mapa se puede apreciar la ubicación de los Centros Mineros de Bolivia de acuerdo al tipo de mineral."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geoinfo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_mineros_de_bolivia_nli6e"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_mineros_de_bolivia_nli6e)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_mineros_de_bolivia_nli6e/metadata.json"
    title: "Metadatos de infospie:layer_centros_mineros_de_bolivia_nli6e en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_mineros_de_bolivia_nli6e/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Centros Mineros de Bolivia"
    alt_label:
      - "infospie:layer_centros_mineros_de_bolivia_nli6e"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_mineros_de_bolivia_nli6e"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_mineros_de_bolivia_nli6e/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8169
      sha256: "2d815485dbb55d449169cef76f47ec13c1b0dbd4bb1e15fdb8ca1622092ff58b"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_mineros_de_bolivia_nli6e/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 23395
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_mineros_de_bolivia_nli6e/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24500
      sha256: "89c9f844e576f0f571c4a6d3a65ec900b758829f7f7d1195506e902900028d4a"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geoinfo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_mineros_de_bolivia_nli6e/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_mineros_de_bolivia_nli6e/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_mineros_de_bolivia_nli6e/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.540012, -22.46041, -57.822697, -9.949539]
---

# Centros Mineros de Bolivia

En el mapa se puede apreciar la ubicación de los Centros Mineros de Bolivia de acuerdo al tipo de mineral.

## Ficha técnica

- **Capa original:** `infospie:layer_centros_mineros_de_bolivia_nli6e`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_mineros_de_bolivia_nli6e`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_mineros_de_bolivia_nli6e)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 77
- **Extensión WGS84:** `[-69.540012, -22.46041, -57.822697, -9.949539]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_mineros_de_bolivia_nli6e/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_mineros_de_bolivia_nli6e) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_mineros_de_bolivia_nli6e`).
[^metadata]: Metadatos de infospie:layer_centros_mineros_de_bolivia_nli6e en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_mineros_de_bolivia_nli6e/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_mineros_de_bolivia_nli6e/datapackage.json`).
