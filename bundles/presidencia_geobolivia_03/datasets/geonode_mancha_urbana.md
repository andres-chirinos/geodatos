---
type: "Dataset"
title: "PDC Cuenca Alta del río La Paz - Mancha Urbana"
description: "El mapa muestra el polígono de centros poblados de áreas amanzanadas, con datos del Censo Nacional de Población y Vivienda 2012. Descripción por campo: • Shape: tipo poligono • nom ciu: Nombre de las ciudades. Este dato fue obtenido de su geoportal del Ministerio de Medio Ambiente y Agua en fecha s…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mancha_urbana"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mancha_urbana)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mancha_urbana/metadata.json"
    title: "Metadatos de geonode:mancha_urbana en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mancha_urbana/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "PDC Cuenca Alta del río La Paz - Mancha Urbana"
    alt_label:
      - "geonode:mancha_urbana"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mancha_urbana"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mancha_urbana/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 37327
      sha256: "b71a0c8716d25c0feb00f2b4b39ca921561e2d4391ab509421cd2d3a29f4c70d"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mancha_urbana/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 101122
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mancha_urbana/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 35840
      sha256: "30a854945402cbb0276831b1926519bddbe0c4b270d6428ee4b38c0d79af6db9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mancha_urbana/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mancha_urbana/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mancha_urbana/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.186667, -16.733797, -67.949688, -16.397085]
---

# PDC Cuenca Alta del río La Paz - Mancha Urbana

El mapa muestra el polígono de centros poblados de áreas amanzanadas, con datos del Censo Nacional de Población y Vivienda 2012. Descripción por campo: • Shape: tipo poligono • nom ciu: Nombre de las ciudades. Este dato fue obtenido de su geoportal del Ministerio de Medio Ambiente y Agua en fecha septiembre del 2022.

## Ficha técnica

- **Capa original:** `geonode:mancha_urbana`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mancha_urbana`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mancha_urbana)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 13
- **Extensión WGS84:** `[-68.186667, -16.733797, -67.949688, -16.397085]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mancha_urbana/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mancha_urbana) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mancha_urbana`).
[^metadata]: Metadatos de geonode:mancha_urbana en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mancha_urbana/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mancha_urbana/datapackage.json`).
