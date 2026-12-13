---
type: "Dataset"
title: "Plan Director de la Cuenca Río Guadalquivir - Isoyetas_ Bolivia"
description: "Muestra la distribución espacial de Isoyetas (Precipitación) del Plan Director de la Cuenca del Río Guadalquivir, que va desde 500 a 1350 mm. Dato del Viceministerio de Recursos Hídricos y Riego a mayo 2017."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_isoyetas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_isoyetas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_isoyetas/metadata.json"
    title: "Metadatos de geonode:cguadalquivir_isoyetas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_isoyetas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director de la Cuenca Río Guadalquivir - Isoyetas_ Bolivia"
    alt_label:
      - "geonode:cguadalquivir_isoyetas"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_isoyetas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_isoyetas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 123561
      sha256: "637c3c8d730dadf68b00f98a86c57515a33037f0ef2da8e203450767119713e8"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_isoyetas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 308304
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_isoyetas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 71849
      sha256: "8a57de9197655034c9acb614c0a22cc09792c11e852fb4598b8eb9c5618735e3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_isoyetas/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_isoyetas/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_isoyetas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.037292, -22.059998, -64.410327, -21.215684]
---

# Plan Director de la Cuenca Río Guadalquivir - Isoyetas_ Bolivia

Muestra la distribución espacial de Isoyetas (Precipitación) del Plan Director de la Cuenca del Río Guadalquivir, que va desde 500 a 1350 mm. Dato del Viceministerio de Recursos Hídricos y Riego a mayo 2017.

## Ficha técnica

- **Capa original:** `geonode:cguadalquivir_isoyetas`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_isoyetas`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_isoyetas)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 33
- **Extensión WGS84:** `[-65.037292, -22.059998, -64.410327, -21.215684]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_isoyetas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_isoyetas) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_isoyetas`).
[^metadata]: Metadatos de geonode:cguadalquivir_isoyetas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_isoyetas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_isoyetas/datapackage.json`).
