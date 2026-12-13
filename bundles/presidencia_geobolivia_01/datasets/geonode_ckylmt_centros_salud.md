---
type: "Dataset"
title: "Plan Director de la Cuenca Katari y Lago Menor del Titicaca - Centros de Salud_ Bolivia"
description: "El mapa muestra los centros de salud que se localizan en el área de intervención de la Cuenca Katari y Lago Menor del Titicaca. Dato del Viceministerio de Recursos Hídricos y Riego a noviembre 2017."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_centros_salud"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_centros_salud)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_centros_salud/metadata.json"
    title: "Metadatos de geonode:ckylmt_centros_salud en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_centros_salud/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director de la Cuenca Katari y Lago Menor del Titicaca - Centros de Salud_ Bolivia"
    alt_label:
      - "geonode:ckylmt_centros_salud"
      - "geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_centros_salud"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_centros_salud/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9253
      sha256: "7ff087b20ec09ab1ec819c7f16d365684d6ea3a38d5664aa9c50417a84cea690"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_centros_salud/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 32476
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_centros_salud/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 31014
      sha256: "1b8ad74e5e2fd2bd195070a524212a72947241c697088cfc88bd4c21ce78916d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_centros_salud/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_centros_salud/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_centros_salud/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.1486, -16.9521, -68.11, -16.0233]
---

# Plan Director de la Cuenca Katari y Lago Menor del Titicaca - Centros de Salud_ Bolivia

El mapa muestra los centros de salud que se localizan en el área de intervención de la Cuenca Katari y Lago Menor del Titicaca. Dato del Viceministerio de Recursos Hídricos y Riego a noviembre 2017.

## Ficha técnica

- **Capa original:** `geonode:ckylmt_centros_salud`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_centros_salud`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_centros_salud)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 121
- **Extensión WGS84:** `[-69.1486, -16.9521, -68.11, -16.0233]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_centros_salud/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_centros_salud) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_centros_salud`).
[^metadata]: Metadatos de geonode:ckylmt_centros_salud en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_centros_salud/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_centros_salud/datapackage.json`).
