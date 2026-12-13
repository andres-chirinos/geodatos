---
type: "Dataset"
title: "Plan Director de la Cuenca Río Guadalquivir – Densidad Poblacional por Microcuencas_ Bolivia"
description: "Muestra la densidad de población de las microcuencas ubicadas en el área del Plan Director de la Cuenca del Río Guadalquivir, Dato del Viceministerio de Recursos Hídricos y Riego a mayo 2017."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_densidad_poblacional"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_densidad_poblacional)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_densidad_poblacional/metadata.json"
    title: "Metadatos de geonode:cguadalquivir_densidad_poblacional en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_densidad_poblacional/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director de la Cuenca Río Guadalquivir – Densidad Poblacional por Microcuencas_ Bolivia"
    alt_label:
      - "geonode:cguadalquivir_densidad_poblacional"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_densidad_poblacional"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_densidad_poblacional/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 487793
      sha256: "f2c543b76e2a80c079821b09f3fd1bac27c44d0b1fe42a7b2a8464c059a2109a"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_densidad_poblacional/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1372575
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_densidad_poblacional/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 168013
      sha256: "5e7a4a845b9d21f5dc5a9a651100e2a93fb2edcb7eb8abb08f979299f7f5a020"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_densidad_poblacional/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_densidad_poblacional/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_densidad_poblacional/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.051032, -22.062101, -64.402476, -21.213589]
---

# Plan Director de la Cuenca Río Guadalquivir – Densidad Poblacional por Microcuencas_ Bolivia

Muestra la densidad de población de las microcuencas ubicadas en el área del Plan Director de la Cuenca del Río Guadalquivir, Dato del Viceministerio de Recursos Hídricos y Riego a mayo 2017.

## Ficha técnica

- **Capa original:** `geonode:cguadalquivir_densidad_poblacional`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_densidad_poblacional`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_densidad_poblacional)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 76
- **Extensión WGS84:** `[-65.051032, -22.062101, -64.402476, -21.213589]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_densidad_poblacional/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_densidad_poblacional) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_densidad_poblacional`).
[^metadata]: Metadatos de geonode:cguadalquivir_densidad_poblacional en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_densidad_poblacional/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_densidad_poblacional/datapackage.json`).
