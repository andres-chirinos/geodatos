---
type: "Dataset"
title: "Presencia de limo"
description: "El mapa presenta las áreas donde este tipo de sedimento se encuentra presente en el suelo."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_presencia_de_limo_p5gcc"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_presencia_de_limo_p5gcc)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_presencia_de_limo_p5gcc/metadata.json"
    title: "Metadatos de infospie:layer_presencia_de_limo_p5gcc en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_presencia_de_limo_p5gcc/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Presencia de limo"
    alt_label:
      - "infospie:layer_presencia_de_limo_p5gcc"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_presencia_de_limo_p5gcc"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_presencia_de_limo_p5gcc/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11113225
      sha256: "6b22f814c8958f5637ecf0dc10250536f2ebe0cbed68986cfd659f596be0751a"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_presencia_de_limo_p5gcc/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 41053226
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_presencia_de_limo_p5gcc/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 6420943
      sha256: "d9d749b2496fc66ccc378385382d1ffcc42eb779b6e5cd8c28f4b6d96c910d1a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_presencia_de_limo_p5gcc/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_presencia_de_limo_p5gcc/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_presencia_de_limo_p5gcc/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644129, -22.904238, -57.454434, -9.672978]
---

# Presencia de limo

El mapa presenta las áreas donde este tipo de sedimento se encuentra presente en el suelo.

## Ficha técnica

- **Capa original:** `infospie:layer_presencia_de_limo_p5gcc`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_presencia_de_limo_p5gcc`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_presencia_de_limo_p5gcc)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1840
- **Extensión WGS84:** `[-69.644129, -22.904238, -57.454434, -9.672978]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_presencia_de_limo_p5gcc/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_presencia_de_limo_p5gcc) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_presencia_de_limo_p5gcc`).
[^metadata]: Metadatos de infospie:layer_presencia_de_limo_p5gcc en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_presencia_de_limo_p5gcc/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_presencia_de_limo_p5gcc/datapackage.json`).
