---
type: "Dataset"
title: "Contenedores de basura en las ciudades de La Paz y El Alto_ 2011"
description: "Este mapa muestra la ubicación geográfica e información de contenedores de residuos sólidos en las ciudades de La Paz y El Alto, la buena ubicación de estos objetos no se debe convertir en una constante molestia para los vecinos si no debe encontrarse en lugares estratégicos. Elaborado por el Progr…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_contenedores_lpea"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_contenedores_lpea)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_contenedores_lpea/metadata.json"
    title: "Metadatos de geonode:contenedores_lpea en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_contenedores_lpea/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Contenedores de basura en las ciudades de La Paz y El Alto_ 2011"
    alt_label:
      - "geonode:contenedores_lpea"
      - "geodatosbolivia_presidencia_geobolivia_geonode_contenedores_lpea"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_contenedores_lpea/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 14440
      sha256: "08242405177831af52adec518c3afba75b390423425211fdb38b920061360e66"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_contenedores_lpea/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 62831
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_contenedores_lpea/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 27876
      sha256: "d17a3a3c0beaa504ffe1d7695e88ab7247523e171c4d0404d957e15d780ee691"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_contenedores_lpea/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_contenedores_lpea/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_contenedores_lpea/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.225346, -16.583173, -68.060624, -16.450129]
---

# Contenedores de basura en las ciudades de La Paz y El Alto_ 2011

Este mapa muestra la ubicación geográfica e información de contenedores de residuos sólidos en las ciudades de La Paz y El Alto, la buena ubicación de estos objetos no se debe convertir en una constante molestia para los vecinos si no debe encontrarse en lugares estratégicos. Elaborado por el Programa Andino de formación y de Investigación sobre la Vulnerabilidad y los Riesgos urbanos - Bolivia, Ecuador, Perú - PACIVUR en el año 2011.

## Ficha técnica

- **Capa original:** `geonode:contenedores_lpea`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_contenedores_lpea`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_contenedores_lpea)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 174
- **Extensión WGS84:** `[-68.225346, -16.583173, -68.060624, -16.450129]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_contenedores_lpea/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_contenedores_lpea) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_contenedores_lpea`).
[^metadata]: Metadatos de geonode:contenedores_lpea en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_contenedores_lpea/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_contenedores_lpea/datapackage.json`).
