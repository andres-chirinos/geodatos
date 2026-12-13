---
type: "Dataset"
title: "Red Enlaces Microondas 2024"
description: "Información geográfica que establece la Red de Enlaces de Microondas (Nodos) de los Operadores que brindan dicho servicio en el Estado Plurinacional de Bolivia. Información obtenida de la Autoridad de Regulación y Fiscalización de Telecomunicaciones y Transportes - ATT (2024)."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_enlace_microondas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_enlace_microondas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_enlace_microondas/metadata.json"
    title: "Metadatos de geonode:enlace_microondas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_enlace_microondas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red Enlaces Microondas 2024"
    alt_label:
      - "geonode:enlace_microondas"
      - "geodatosbolivia_presidencia_geobolivia_geonode_enlace_microondas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_enlace_microondas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 217613
      sha256: "c06b36ad0a8e5c5f7488055cdb661f4c2c1aa61f080460015baa232055427306"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_enlace_microondas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1245915
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_enlace_microondas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 87853
      sha256: "d66429ea61ecd1b60bb2aaf62b4907b00135d4a90c2108da7460ec280ddb2de8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_enlace_microondas/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_enlace_microondas/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_enlace_microondas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.4664, -22.73295, -57.719369, -10.328247]
---

# Red Enlaces Microondas 2024

Información geográfica que establece la Red de Enlaces de Microondas (Nodos) de los Operadores que brindan dicho servicio en el Estado Plurinacional de Bolivia. Información obtenida de la Autoridad de Regulación y Fiscalización de Telecomunicaciones y Transportes - ATT (2024).

## Ficha técnica

- **Capa original:** `geonode:enlace_microondas`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_enlace_microondas`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_enlace_microondas)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3872
- **Extensión WGS84:** `[-69.4664, -22.73295, -57.719369, -10.328247]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_enlace_microondas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_enlace_microondas) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_enlace_microondas`).
[^metadata]: Metadatos de geonode:enlace_microondas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_enlace_microondas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_enlace_microondas/datapackage.json`).
