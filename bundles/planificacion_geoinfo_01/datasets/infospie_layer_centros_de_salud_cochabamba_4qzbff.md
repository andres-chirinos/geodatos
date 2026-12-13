---
type: "Dataset"
title: "Centros de Salud Cochabamba"
description: "El mapa presenta la distribución de los centros de salud en el municipio de cochabamba."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_de_salud_cochabamba_4qzbff"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_de_salud_cochabamba_4qzbff)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_de_salud_cochabamba_4qzbff/metadata.json"
    title: "Metadatos de infospie:layer_centros_de_salud_cochabamba_4qzbff en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_de_salud_cochabamba_4qzbff/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Centros de Salud Cochabamba"
    alt_label:
      - "infospie:layer_centros_de_salud_cochabamba_4qzbff"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_de_salud_cochabamba_4qzbff"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_de_salud_cochabamba_4qzbff/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11777
      sha256: "2a022cead1d2b9181f3f00e4a799a56b5ec7a29c5f2f6b7f957ebfba7b139559"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_de_salud_cochabamba_4qzbff/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 49091
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_de_salud_cochabamba_4qzbff/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 29030
      sha256: "04cd7b805182e5761f09e5d7866886aaf0b2b5b28c9946c02d3f585f5afa6d55"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_de_salud_cochabamba_4qzbff/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_de_salud_cochabamba_4qzbff/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_de_salud_cochabamba_4qzbff/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.467227, -17.808, -65.626634, -17.297]
---

# Centros de Salud Cochabamba

El mapa presenta la distribución de los centros de salud en el municipio de cochabamba.

## Ficha técnica

- **Capa original:** `infospie:layer_centros_de_salud_cochabamba_4qzbff`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_de_salud_cochabamba_4qzbff`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_de_salud_cochabamba_4qzbff)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 146
- **Extensión WGS84:** `[-66.467227, -17.808, -65.626634, -17.297]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_de_salud_cochabamba_4qzbff/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_de_salud_cochabamba_4qzbff) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_de_salud_cochabamba_4qzbff`).
[^metadata]: Metadatos de infospie:layer_centros_de_salud_cochabamba_4qzbff en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_de_salud_cochabamba_4qzbff/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_de_salud_cochabamba_4qzbff/datapackage.json`).
