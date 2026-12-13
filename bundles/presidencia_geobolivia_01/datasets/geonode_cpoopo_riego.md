---
type: "Dataset"
title: "Plan Director Cuenca Lago Poopó - Hidrología Sistemas de Riego_ Bolivia"
description: "El mapa muestra la ubicación del Sistema de Riego en la Cuenca del Lago Poopó, corresponde a 119 proyectos relacionados a construcción, mejoramiento y ampliación de sistemas de microriego y riego. Dato del Viceministerio de Recursos Hídricos y Riego a octubre 2016."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_riego"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_riego)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_riego/metadata.json"
    title: "Metadatos de geonode:cpoopo_riego en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_riego/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Lago Poopó - Hidrología Sistemas de Riego_ Bolivia"
    alt_label:
      - "geonode:cpoopo_riego"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_riego"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_riego/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 17757
      sha256: "a82a7ac8a1fc6204f80e8c87aba1cedb440fc9dd159a617710db2c2acdf9441c"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_riego/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 67729
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_riego/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 37767
      sha256: "29ae5ccfa2ba45f2b64c3e59e622a0e44071e0930d1395c9f9eea4e46f1565b6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_riego/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_riego/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_riego/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.047384, -19.432786, -66.58947, -17.403616]
---

# Plan Director Cuenca Lago Poopó - Hidrología Sistemas de Riego_ Bolivia

El mapa muestra la ubicación del Sistema de Riego en la Cuenca del Lago Poopó, corresponde a 119 proyectos relacionados a construcción, mejoramiento y ampliación de sistemas de microriego y riego. Dato del Viceministerio de Recursos Hídricos y Riego a octubre 2016.

## Ficha técnica

- **Capa original:** `geonode:cpoopo_riego`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_riego`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_riego)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 119
- **Extensión WGS84:** `[-68.047384, -19.432786, -66.58947, -17.403616]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_riego/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_riego) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_riego`).
[^metadata]: Metadatos de geonode:cpoopo_riego en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_riego/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_riego/datapackage.json`).
