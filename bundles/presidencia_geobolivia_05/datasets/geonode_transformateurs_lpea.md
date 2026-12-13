---
type: "Dataset"
title: "Transformadores electricos de las ciudades de La Paz y El Alto_ 2011"
description: "Este mapa representa los postes de transformación de las líneas de alta tensión para el suministro de energía en las ciudades de La Paz y El Alto. Elaborado por el Programa Andino de formación y de Investigación sobre la Vulnerabilidad y los Riesgos urbanos - Bolivia, Ecuador, Perú - PACIVUR en el…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_transformateurs_lpea"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_transformateurs_lpea)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_transformateurs_lpea/metadata.json"
    title: "Metadatos de geonode:transformateurs_lpea en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_transformateurs_lpea/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Transformadores electricos de las ciudades de La Paz y El Alto_ 2011"
    alt_label:
      - "geonode:transformateurs_lpea"
      - "geodatosbolivia_presidencia_geobolivia_geonode_transformateurs_lpea"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_transformateurs_lpea/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5033
      sha256: "d263732035e8c944c0f95f4ccfdbfc533f9c0ef9c504e425c91dbb72d6360757"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_transformateurs_lpea/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10681
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_transformateurs_lpea/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19324
      sha256: "4ecbc70507feeb2d0338c4da600a7f1b9de27c1aef2e854f9bfa68c7454b2207"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_transformateurs_lpea/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_transformateurs_lpea/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_transformateurs_lpea/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.039467, -17.967667, -67.0461, -15.804782]
---

# Transformadores electricos de las ciudades de La Paz y El Alto_ 2011

Este mapa representa los postes de transformación de las líneas de alta tensión para el suministro de energía en las ciudades de La Paz y El Alto. Elaborado por el Programa Andino de formación y de Investigación sobre la Vulnerabilidad y los Riesgos urbanos - Bolivia, Ecuador, Perú - PACIVUR en el año 2011.

## Ficha técnica

- **Capa original:** `geonode:transformateurs_lpea`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_transformateurs_lpea`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_transformateurs_lpea)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 30
- **Extensión WGS84:** `[-69.039467, -17.967667, -67.0461, -15.804782]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_transformateurs_lpea/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_transformateurs_lpea) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_transformateurs_lpea`).
[^metadata]: Metadatos de geonode:transformateurs_lpea en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_transformateurs_lpea/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_transformateurs_lpea/datapackage.json`).
