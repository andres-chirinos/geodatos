---
type: "Dataset"
title: "circuitos_turisticos_2024"
description: "No abstract provided"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_circuitos_turisticos_2024"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_circuitos_turisticos_2024)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_circuitos_turisticos_2024/metadata.json"
    title: "Metadatos de geonode:circuitos_turisticos_2024 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_circuitos_turisticos_2024/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "circuitos_turisticos_2024"
    alt_label:
      - "geonode:circuitos_turisticos_2024"
      - "geodatosbolivia_presidencia_geobolivia_geonode_circuitos_turisticos_2024"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_circuitos_turisticos_2024/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 150198
      sha256: "2580feef932bb94534abdbabde400553d7cdb22acb47a522fc0c349bb1603c46"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_circuitos_turisticos_2024/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 342680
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_circuitos_turisticos_2024/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_circuitos_turisticos_2024/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_circuitos_turisticos_2024/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.532833, -22.87324, -65.73152, -18.049414]
---

# circuitos_turisticos_2024

No abstract provided

## Ficha técnica

- **Capa original:** `geonode:circuitos_turisticos_2024`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_circuitos_turisticos_2024`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_circuitos_turisticos_2024)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 44
- **Extensión WGS84:** `[-68.532833, -22.87324, -65.73152, -18.049414]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_circuitos_turisticos_2024/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_circuitos_turisticos_2024) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_circuitos_turisticos_2024`).
[^metadata]: Metadatos de geonode:circuitos_turisticos_2024 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_circuitos_turisticos_2024/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_circuitos_turisticos_2024/datapackage.json`).
