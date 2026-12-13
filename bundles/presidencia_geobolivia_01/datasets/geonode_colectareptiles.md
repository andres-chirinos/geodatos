---
type: "Dataset"
title: "Mapa de sitios de colecta de reptiles en el departamento de Santa Cruz, Bolivia 2011"
description: "Este mapa representa la distribución espacial de la información sobre los lugares en los que se tomaron muestras de especies de reptiles (nombre científico y nombre local). Elaborado por el Plan de Ordenamiento Territorial en el Departamento de Santa Cruz en el año 2011 a escala 1:100000."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_colectareptiles"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_colectareptiles)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_colectareptiles/metadata.json"
    title: "Metadatos de geonode:colectareptiles en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_colectareptiles/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de sitios de colecta de reptiles en el departamento de Santa Cruz, Bolivia 2011"
    alt_label:
      - "geonode:colectareptiles"
      - "geodatosbolivia_presidencia_geobolivia_geonode_colectareptiles"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_colectareptiles/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 53690
      sha256: "411aaba786105a14bf3413ba4f7482da42fb445855640f18a529323ebccb23c4"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_colectareptiles/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1149599
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_colectareptiles/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 44117
      sha256: "e98f98483623052acbf06a1e80417b1c517320017bbe1edaf0bc9a8601f6ffaf"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_colectareptiles/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_colectareptiles/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_colectareptiles/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.78328, -20.28333, -57.50639, -13.55]
---

# Mapa de sitios de colecta de reptiles en el departamento de Santa Cruz, Bolivia 2011

Este mapa representa la distribución espacial de la información sobre los lugares en los que se tomaron muestras de especies de reptiles (nombre científico y nombre local). Elaborado por el Plan de Ordenamiento Territorial en el Departamento de Santa Cruz en el año 2011 a escala 1:100000.

## Ficha técnica

- **Capa original:** `geonode:colectareptiles`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_colectareptiles`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_colectareptiles)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2077
- **Extensión WGS84:** `[-64.78328, -20.28333, -57.50639, -13.55]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_colectareptiles/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_colectareptiles) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_colectareptiles`).
[^metadata]: Metadatos de geonode:colectareptiles en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_colectareptiles/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_colectareptiles/datapackage.json`).
