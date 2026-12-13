---
type: "Dataset"
title: "Rutas de recoleccion de residuos solidos de las ciudades de La Paz y El Alto_ 2011"
description: "Este mapa muestra la ubicación geográfica e información sobre las rutas de recolección de residuos sólidos en las ciudades de La Paz y El Alto. Elaborado por el Programa Andino de formación y de Investigación sobre la Vulnerabilidad y los Riesgos urbanos - Bolivia, Ecuador, Perú - PACIVUR en el año…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_rutas_recoleccion_lpea"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_rutas_recoleccion_lpea)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rutas_recoleccion_lpea/metadata.json"
    title: "Metadatos de geonode:rutas_recoleccion_lpea en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rutas_recoleccion_lpea/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Rutas de recoleccion de residuos solidos de las ciudades de La Paz y El Alto_ 2011"
    alt_label:
      - "geonode:rutas_recoleccion_lpea"
      - "geodatosbolivia_presidencia_geobolivia_geonode_rutas_recoleccion_lpea"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_rutas_recoleccion_lpea/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 356306
      sha256: "b95fac06f34e86bb9ef05f8506706580066def7eeaa86bdc47e2fc2776f481ac"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_rutas_recoleccion_lpea/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 751381
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_rutas_recoleccion_lpea/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 249411
      sha256: "a0db55b97d8889930c81784d3c99ba846c3d082e8f4077f7616fbddc30a9ec65"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rutas_recoleccion_lpea/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rutas_recoleccion_lpea/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rutas_recoleccion_lpea/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.259064, -16.625042, -68.029082, -16.43798]
---

# Rutas de recoleccion de residuos solidos de las ciudades de La Paz y El Alto_ 2011

Este mapa muestra la ubicación geográfica e información sobre las rutas de recolección de residuos sólidos en las ciudades de La Paz y El Alto. Elaborado por el Programa Andino de formación y de Investigación sobre la Vulnerabilidad y los Riesgos urbanos - Bolivia, Ecuador, Perú - PACIVUR en el año 2011.

## Ficha técnica

- **Capa original:** `geonode:rutas_recoleccion_lpea`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_rutas_recoleccion_lpea`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_rutas_recoleccion_lpea)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 155
- **Extensión WGS84:** `[-68.259064, -16.625042, -68.029082, -16.43798]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rutas_recoleccion_lpea/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_rutas_recoleccion_lpea) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_rutas_recoleccion_lpea`).
[^metadata]: Metadatos de geonode:rutas_recoleccion_lpea en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rutas_recoleccion_lpea/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rutas_recoleccion_lpea/datapackage.json`).
