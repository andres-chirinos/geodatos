---
type: "Dataset"
title: "Mapa Densidad de población permanente en la cuenca del altiplano del departamento de La Paz, 1998"
description: "Este mapa muestra la relación existente entre el numero de habitantes de una región administrativa por kilómetro cuadrado, en cuatro clases poblacionales. Producido por el Proyecto de Zonificación Agroecológica y Establecimiento de una Base de Datos y Red de Sistema de Información Geográfica en Bol…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_densidad"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_densidad)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_densidad/metadata.json"
    title: "Metadatos de geonode:densidad en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_densidad/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa Densidad de población permanente en la cuenca del altiplano del departamento de La Paz, 1998"
    alt_label:
      - "geonode:densidad"
      - "geodatosbolivia_presidencia_geobolivia_geonode_densidad"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_densidad/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 112743
      sha256: "b8abf13c61e531487a85a6267563479c8e9369cfe9b962b22843fbf3968b3647"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_densidad/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 294496
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_densidad/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 93614
      sha256: "d0c9a21b04f5a47b89ff3058483a6beef122077ec4a2b5c1b00046c0ef15dafe"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_densidad/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_densidad/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_densidad/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.643946, -18.059989, -67.461332, -14.655476]
---

# Mapa Densidad de población permanente en la cuenca del altiplano del departamento de La Paz, 1998

Este mapa muestra la relación existente entre el numero de habitantes de una región administrativa por kilómetro cuadrado, en cuatro clases poblacionales. Producido por el Proyecto de Zonificación Agroecológica y Establecimiento de una Base de Datos y Red de Sistema de Información Geográfica en Bolivia - ZONISIG en el año 1998

## Ficha técnica

- **Capa original:** `geonode:densidad`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_densidad`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_densidad)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 41
- **Extensión WGS84:** `[-69.643946, -18.059989, -67.461332, -14.655476]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_densidad/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_densidad) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_densidad`).
[^metadata]: Metadatos de geonode:densidad en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_densidad/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_densidad/datapackage.json`).
