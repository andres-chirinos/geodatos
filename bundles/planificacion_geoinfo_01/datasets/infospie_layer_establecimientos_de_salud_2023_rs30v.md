---
type: "Dataset"
title: "layer_establecimientos_de_salud_2023_rs30v"
description: "Capa vectorial infospie:layer_establecimientos_de_salud_2023_rs30v de Sistema GeoInfo del Ministerio de Planificación archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_establecimientos_de_salud_2023_rs30v"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_establecimientos_de_salud_2023_rs30v)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_establecimientos_de_salud_2023_rs30v/metadata.json"
    title: "Metadatos de infospie:layer_establecimientos_de_salud_2023_rs30v en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_establecimientos_de_salud_2023_rs30v/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_establecimientos_de_salud_2023_rs30v"
    alt_label:
      - "infospie:layer_establecimientos_de_salud_2023_rs30v"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_establecimientos_de_salud_2023_rs30v"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_establecimientos_de_salud_2023_rs30v/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 238161
      sha256: "c060ef87312db89d0e7b7909f40a56921844432708de6a1bc61f8eec43815a4f"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_establecimientos_de_salud_2023_rs30v/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1870935
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_establecimientos_de_salud_2023_rs30v/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 124712
      sha256: "02f5a3a87273deeaf50452409acc30924099c9fe3794694858220793fbdc0972"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_establecimientos_de_salud_2023_rs30v/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_establecimientos_de_salud_2023_rs30v/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_establecimientos_de_salud_2023_rs30v/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.564326, -22.851448, -57.712307, -9.704484]
---

# layer_establecimientos_de_salud_2023_rs30v

Capa vectorial infospie:layer_establecimientos_de_salud_2023_rs30v de Sistema GeoInfo del Ministerio de Planificación archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infospie:layer_establecimientos_de_salud_2023_rs30v`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_establecimientos_de_salud_2023_rs30v`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_establecimientos_de_salud_2023_rs30v)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3205
- **Extensión WGS84:** `[-69.564326, -22.851448, -57.712307, -9.704484]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_establecimientos_de_salud_2023_rs30v/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_establecimientos_de_salud_2023_rs30v) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_establecimientos_de_salud_2023_rs30v`).
[^metadata]: Metadatos de infospie:layer_establecimientos_de_salud_2023_rs30v en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_establecimientos_de_salud_2023_rs30v/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_establecimientos_de_salud_2023_rs30v/datapackage.json`).
