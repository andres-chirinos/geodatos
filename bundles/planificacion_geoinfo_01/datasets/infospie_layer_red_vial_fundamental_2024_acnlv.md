---
type: "Dataset"
title: "Red Vial Fundamental 2024"
description: "El mapa presenta la Red Vial Fundamental en el territorio nacional, la longitud se encuentra en kilómetros, vinculan las capitales políticas de los departamentos o permiten la vinculación de carácter internacional conectándose con las carreteras principales existentes de los países limítrofes y/o c…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_red_vial_fundamental_2024_acnlv"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_red_vial_fundamental_2024_acnlv)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_vial_fundamental_2024_acnlv/metadata.json"
    title: "Metadatos de infospie:layer_red_vial_fundamental_2024_acnlv en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_vial_fundamental_2024_acnlv/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red Vial Fundamental 2024"
    alt_label:
      - "infospie:layer_red_vial_fundamental_2024_acnlv"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_red_vial_fundamental_2024_acnlv"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_red_vial_fundamental_2024_acnlv/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6871784
      sha256: "8d8f38ffc92d7778759d615c70328fa09452abc00e8b2641cc4dca18ec709835"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_red_vial_fundamental_2024_acnlv/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 16262652
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_red_vial_fundamental_2024_acnlv/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 452005
      sha256: "2f4ba0f3da8c4c65c4498fda6679b0ef9f8f8f9d20e8e01e3713b82bbdb88e04"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_vial_fundamental_2024_acnlv/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_vial_fundamental_2024_acnlv/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_vial_fundamental_2024_acnlv/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.594864, -22.735425, -57.707988, -10.808227]
---

# Red Vial Fundamental 2024

El mapa presenta la Red Vial Fundamental en el territorio nacional, la longitud se encuentra en kilómetros, vinculan las capitales políticas de los departamentos o permiten la vinculación de carácter internacional conectándose con las carreteras principales existentes de los países limítrofes y/o conectan en los puntos adecuados dos o más carreteras de Red Fundamental.

## Ficha técnica

- **Capa original:** `infospie:layer_red_vial_fundamental_2024_acnlv`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_red_vial_fundamental_2024_acnlv`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_red_vial_fundamental_2024_acnlv)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 316
- **Extensión WGS84:** `[-69.594864, -22.735425, -57.707988, -10.808227]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_vial_fundamental_2024_acnlv/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_red_vial_fundamental_2024_acnlv) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_red_vial_fundamental_2024_acnlv`).
[^metadata]: Metadatos de infospie:layer_red_vial_fundamental_2024_acnlv en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_vial_fundamental_2024_acnlv/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_vial_fundamental_2024_acnlv/datapackage.json`).
