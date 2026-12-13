---
type: "Dataset"
title: "Distribución Espacial de Vicuña_ Bolivia 2020"
description: "El mapa muestra la distribución espacial de las vicuñas en el territorio nacional, localizada principalmente en los departamentos de La Paz, Oruro y Potosí, que la conservación de la vicuña constituye una alternativa de producción económica en beneficio del poblador andino, información obtenida del…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_distribucion_vicuna_dgbap"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_distribucion_vicuna_dgbap)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distribucion_vicuna_dgbap/metadata.json"
    title: "Metadatos de geonode:distribucion_vicuna_dgbap en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distribucion_vicuna_dgbap/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Distribución Espacial de Vicuña_ Bolivia 2020"
    alt_label:
      - "geonode:distribucion_vicuna_dgbap"
      - "geodatosbolivia_presidencia_geobolivia_geonode_distribucion_vicuna_dgbap"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_distribucion_vicuna_dgbap/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 34894
      sha256: "10e54af2e45a9e13e5606733d986263e9b3dfa21720c2e53524e00109b75185e"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_distribucion_vicuna_dgbap/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 71085
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_distribucion_vicuna_dgbap/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 47451
      sha256: "8037d726d23a44fd954578909d35cd1d5463bd79c747c040813aa8efbb188f06"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distribucion_vicuna_dgbap/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distribucion_vicuna_dgbap/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distribucion_vicuna_dgbap/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.656309, -22.899303, -64.914561, -14.702504]
---

# Distribución Espacial de Vicuña_ Bolivia 2020

El mapa muestra la distribución espacial de las vicuñas en el territorio nacional, localizada principalmente en los departamentos de La Paz, Oruro y Potosí, que la conservación de la vicuña constituye una alternativa de producción económica en beneficio del poblador andino, información obtenida del Viceministerio de Medio Ambiente, Biodiversidad, Cambios Climáticos y Gestión y Desarrollo Forestal a fecha septiembre del 2020.

## Ficha técnica

- **Capa original:** `geonode:distribucion_vicuna_dgbap`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_distribucion_vicuna_dgbap`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_distribucion_vicuna_dgbap)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-69.656309, -22.899303, -64.914561, -14.702504]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distribucion_vicuna_dgbap/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_distribucion_vicuna_dgbap) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_distribucion_vicuna_dgbap`).
[^metadata]: Metadatos de geonode:distribucion_vicuna_dgbap en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distribucion_vicuna_dgbap/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distribucion_vicuna_dgbap/datapackage.json`).
