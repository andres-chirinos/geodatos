---
type: "Dataset"
title: "Plan Director de la Cuenca Río Guadalquivir - Salud_ Bolivia"
description: "Muestra la ubicación de Centros de Salud ubicados en el área del Plan Director de la Cuenca del Río Guadalquivir. Diferencia entre postas de primer nivel, centros de segundo nivel y hospitales de tercer nivel. Dato del Viceministerio de Recursos Hídricos y Riego a mayo 2017."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_estsalud"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_estsalud)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_estsalud/metadata.json"
    title: "Metadatos de geonode:cguadalquivir_estsalud en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_estsalud/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director de la Cuenca Río Guadalquivir - Salud_ Bolivia"
    alt_label:
      - "geonode:cguadalquivir_estsalud"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_estsalud"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_estsalud/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6008
      sha256: "354b28bed0569632ff90f5d1427d9b4a2666c6976f5492e39cb5f3044d635e38"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_estsalud/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 13419
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_estsalud/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22446
      sha256: "5a6b558bb7a349ff594d3e3d1c5724928ff83d0d9d67c6e833f04a60f95b22ea"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_estsalud/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_estsalud/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_estsalud/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.981583, -22.000428, -64.439, -21.342]
---

# Plan Director de la Cuenca Río Guadalquivir - Salud_ Bolivia

Muestra la ubicación de Centros de Salud ubicados en el área del Plan Director de la Cuenca del Río Guadalquivir. Diferencia entre postas de primer nivel, centros de segundo nivel y hospitales de tercer nivel. Dato del Viceministerio de Recursos Hídricos y Riego a mayo 2017.

## Ficha técnica

- **Capa original:** `geonode:cguadalquivir_estsalud`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_estsalud`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_estsalud)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 42
- **Extensión WGS84:** `[-64.981583, -22.000428, -64.439, -21.342]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_estsalud/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_estsalud) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_estsalud`).
[^metadata]: Metadatos de geonode:cguadalquivir_estsalud en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_estsalud/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_estsalud/datapackage.json`).
