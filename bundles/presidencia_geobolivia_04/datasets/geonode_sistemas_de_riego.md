---
type: "Dataset"
title: "Sistemas de Riego Cofinanciadas por el FONADIN, Bolivia 2018"
description: "El mapa muestra los 47 proyectos de sistemas de riego cofinanciados por FONADIN, en el territorio nacional, estos proyectos son la construcción de: Batería de atajados, Canalización de Riego, Sistemas de Microriego y Riego. Información obtenida del Fondo Nacional de Desarrollo Integral (FONADIN), d…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_sistemas_de_riego"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_sistemas_de_riego)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sistemas_de_riego/metadata.json"
    title: "Metadatos de geonode:sistemas_de_riego en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sistemas_de_riego/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Sistemas de Riego Cofinanciadas por el FONADIN, Bolivia 2018"
    alt_label:
      - "geonode:sistemas_de_riego"
      - "geodatosbolivia_presidencia_geobolivia_geonode_sistemas_de_riego"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_sistemas_de_riego/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10408
      sha256: "48ffd1837eabe9f68651213f09ec5cdd905483f7172395cb8e2813a17eafaf48"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_sistemas_de_riego/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 28041
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_sistemas_de_riego/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 33010
      sha256: "54f2ecce71d0770e07e73e4ca70c0502528fb53f439ed1bd5107865e3c13209a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sistemas_de_riego/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sistemas_de_riego/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sistemas_de_riego/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.83449, -18.860643, -65.186673, -16.801946]
---

# Sistemas de Riego Cofinanciadas por el FONADIN, Bolivia 2018

El mapa muestra los 47 proyectos de sistemas de riego cofinanciados por FONADIN, en el territorio nacional, estos proyectos son la construcción de: Batería de atajados, Canalización de Riego, Sistemas de Microriego y Riego. Información obtenida del Fondo Nacional de Desarrollo Integral (FONADIN), dato publicado el 9 de mayo 2018.

## Ficha técnica

- **Capa original:** `geonode:sistemas_de_riego`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_sistemas_de_riego`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_sistemas_de_riego)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 47
- **Extensión WGS84:** `[-66.83449, -18.860643, -65.186673, -16.801946]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sistemas_de_riego/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_sistemas_de_riego) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_sistemas_de_riego`).
[^metadata]: Metadatos de geonode:sistemas_de_riego en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sistemas_de_riego/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sistemas_de_riego/datapackage.json`).
