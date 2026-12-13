---
type: "Dataset"
title: "destinos_turisticos_lp_or"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_destinos_turisticos_lp_or"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_destinos_turisticos_lp_or)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_destinos_turisticos_lp_or/metadata.json"
    title: "Metadatos de geonode:destinos_turisticos_lp_or en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_destinos_turisticos_lp_or/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "destinos_turisticos_lp_or"
    alt_label:
      - "geonode:destinos_turisticos_lp_or"
      - "geodatosbolivia_presidencia_geobolivia_geonode_destinos_turisticos_lp_or"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_destinos_turisticos_lp_or/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4989
      sha256: "f8690815a1e4c3abbeee84893ec805a3e4d4471c10a3204b97ab19ce39dc5b3f"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_destinos_turisticos_lp_or/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5082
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_destinos_turisticos_lp_or/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_destinos_turisticos_lp_or/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_destinos_turisticos_lp_or/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.252055, -18.12826, -66.903494, -14.189209]
---

# destinos_turisticos_lp_or

No abstract provided

## Ficha técnica

- **Capa original:** `geonode:destinos_turisticos_lp_or`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_destinos_turisticos_lp_or`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_destinos_turisticos_lp_or)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 11
- **Extensión WGS84:** `[-69.252055, -18.12826, -66.903494, -14.189209]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_destinos_turisticos_lp_or/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_destinos_turisticos_lp_or) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_destinos_turisticos_lp_or`).
[^metadata]: Metadatos de geonode:destinos_turisticos_lp_or en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_destinos_turisticos_lp_or/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_destinos_turisticos_lp_or/datapackage.json`).
