---
type: "Dataset"
title: "Plan Director Cuenca Lago Poopó - Estaciones Meteorológicas_ Bolivia"
description: "El mapa muestra la georreferenciación e información relevante de las 72 estaciones meteorológicas ubicadas a dentro y al contorno de la Cuenca del Lago Poopó, dato del Viceministerio de Recursos Hídricos y Riego a noviembre 2016."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_estacion_metereologica"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_estacion_metereologica)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_estacion_metereologica/metadata.json"
    title: "Metadatos de geonode:cpoopo_estacion_metereologica en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_estacion_metereologica/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Lago Poopó - Estaciones Meteorológicas_ Bolivia"
    alt_label:
      - "geonode:cpoopo_estacion_metereologica"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_estacion_metereologica"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_estacion_metereologica/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7747
      sha256: "d86e401bc97c3bcf9466379518fe437b659c6b1474f4f82c3ec45542e6e66c94"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_estacion_metereologica/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 30380
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_estacion_metereologica/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 27639
      sha256: "aed94476271dfc1f71c8d16822bc1d502ed8d763fb1b08a95d2bd63619003d00"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_estacion_metereologica/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_estacion_metereologica/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_estacion_metereologica/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.17, -20.1, -66.18, -17.05]
---

# Plan Director Cuenca Lago Poopó - Estaciones Meteorológicas_ Bolivia

El mapa muestra la georreferenciación e información relevante de las 72 estaciones meteorológicas ubicadas a dentro y al contorno de la Cuenca del Lago Poopó, dato del Viceministerio de Recursos Hídricos y Riego a noviembre 2016.

## Ficha técnica

- **Capa original:** `geonode:cpoopo_estacion_metereologica`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_estacion_metereologica`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_estacion_metereologica)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 72
- **Extensión WGS84:** `[-68.17, -20.1, -66.18, -17.05]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_estacion_metereologica/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_estacion_metereologica) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_estacion_metereologica`).
[^metadata]: Metadatos de geonode:cpoopo_estacion_metereologica en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_estacion_metereologica/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_estacion_metereologica/datapackage.json`).
