---
type: "Dataset"
title: "Plan Director de la Cuenca Katari y Lago Menor del Titicaca - Riego_ Bolivia"
description: "El mapa muestra los proyectos de riego y microriego en el área de intervención de la Cuenca Katari y Lago Menor del Titicaca, parte el programa Mi Agua. Información proporcionada por el Viceministerio de Recursos Hídricos y Riego dato a fecha noviembre 2017."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_mi_agua_riego"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_mi_agua_riego)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_mi_agua_riego/metadata.json"
    title: "Metadatos de geonode:ckylmt_mi_agua_riego en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_mi_agua_riego/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director de la Cuenca Katari y Lago Menor del Titicaca - Riego_ Bolivia"
    alt_label:
      - "geonode:ckylmt_mi_agua_riego"
      - "geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_mi_agua_riego"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_mi_agua_riego/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7338
      sha256: "0ece8c8604724cc2a2a997b9b8b718aa2a6825dcc64d843898decfd2dc8e77b9"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_mi_agua_riego/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 15891
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_mi_agua_riego/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25451
      sha256: "9ba869d44b4d583e0b45dccae955dd48be395b19ba66487594c15261cbb8e5d5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_mi_agua_riego/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_mi_agua_riego/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_mi_agua_riego/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.965983, -16.950298, -68.118757, -16.15359]
---

# Plan Director de la Cuenca Katari y Lago Menor del Titicaca - Riego_ Bolivia

El mapa muestra los proyectos de riego y microriego en el área de intervención de la Cuenca Katari y Lago Menor del Titicaca, parte el programa Mi Agua. Información proporcionada por el Viceministerio de Recursos Hídricos y Riego dato a fecha noviembre 2017.

## Ficha técnica

- **Capa original:** `geonode:ckylmt_mi_agua_riego`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_mi_agua_riego`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_mi_agua_riego)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 36
- **Extensión WGS84:** `[-68.965983, -16.950298, -68.118757, -16.15359]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_mi_agua_riego/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_mi_agua_riego) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_mi_agua_riego`).
[^metadata]: Metadatos de geonode:ckylmt_mi_agua_riego en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_mi_agua_riego/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_mi_agua_riego/datapackage.json`).
