---
type: "Dataset"
title: "Plan Director de la Cuenca Río Guadalquivir - Límite Cuenca_ Bolivia"
description: "El mapa muestra el límite de la unidad hidrográfica del Plan Director de la Cuenca del Río Guadalquivir, con una área aproximada de 3.194,68 Km2. Dato del Viceministerio de Recursos Hídricos y Riego a noviembre 2016."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_limite_cuenca"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_limite_cuenca)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_limite_cuenca/metadata.json"
    title: "Metadatos de geonode:cguadalquivir_limite_cuenca en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_limite_cuenca/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director de la Cuenca Río Guadalquivir - Límite Cuenca_ Bolivia"
    alt_label:
      - "geonode:cguadalquivir_limite_cuenca"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_limite_cuenca"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_limite_cuenca/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 155322
      sha256: "98e228990bba51c35760f0ac8bd2d5ee3753d190228815563b53881b461b1a2c"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_limite_cuenca/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 310541
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_limite_cuenca/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 42706
      sha256: "5ae8983daafced66762f1840ffd9ad9f0c407a5711d0b174384ad4856db914ba"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_limite_cuenca/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_limite_cuenca/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_limite_cuenca/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.051032, -22.062101, -64.402476, -21.213589]
---

# Plan Director de la Cuenca Río Guadalquivir - Límite Cuenca_ Bolivia

El mapa muestra el límite de la unidad hidrográfica del Plan Director de la Cuenca del Río Guadalquivir, con una área aproximada de 3.194,68 Km2. Dato del Viceministerio de Recursos Hídricos y Riego a noviembre 2016.

## Ficha técnica

- **Capa original:** `geonode:cguadalquivir_limite_cuenca`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_limite_cuenca`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_limite_cuenca)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.051032, -22.062101, -64.402476, -21.213589]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_limite_cuenca/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_limite_cuenca) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_limite_cuenca`).
[^metadata]: Metadatos de geonode:cguadalquivir_limite_cuenca en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_limite_cuenca/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_limite_cuenca/datapackage.json`).
