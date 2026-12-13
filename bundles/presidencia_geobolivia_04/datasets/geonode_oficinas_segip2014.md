---
type: "Dataset"
title: "Mapa de oficinas del Servicio General de Identificación Personal(SEGIP)"
description: "El mapa muestra información espacial de la distribución y localización de las oficinas del Servicio General de Identificación Personal(SEGIP), institución facultada por Ley para emitir Cédula de Identidad y licencias para conducir del Servicio General de Licencias para Conducir (SEGELIC) en todo lo…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_oficinas_segip2014"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_oficinas_segip2014)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficinas_segip2014/metadata.json"
    title: "Metadatos de geonode:oficinas_segip2014 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficinas_segip2014/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de oficinas del Servicio General de Identificación Personal(SEGIP)"
    alt_label:
      - "geonode:oficinas_segip2014"
      - "geodatosbolivia_presidencia_geobolivia_geonode_oficinas_segip2014"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_oficinas_segip2014/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8104
      sha256: "9c1e942a431143a198005c8d7382369aaa7dd133c0c9277c676a4d92f9bb3639"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_oficinas_segip2014/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 18989
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_oficinas_segip2014/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21633
      sha256: "82767eb8a44ca7a695f6e5e5d0d333f6ad080f621570bdd8c0ff6fc618b7b664"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficinas_segip2014/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficinas_segip2014/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficinas_segip2014/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.769609, -22.732827, -57.795961, -10.815181]
---

# Mapa de oficinas del Servicio General de Identificación Personal(SEGIP)

El mapa muestra información espacial de la distribución y localización de las oficinas del Servicio General de Identificación Personal(SEGIP), institución facultada por Ley para emitir Cédula de Identidad y licencias para conducir del Servicio General de Licencias para Conducir (SEGELIC) en todo lo largo y ancho del Estado Plurinacional de Bolivia. Elaborado por GeoBolivia en el año 2014.

## Ficha técnica

- **Capa original:** `geonode:oficinas_segip2014`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_oficinas_segip2014`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_oficinas_segip2014)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 51
- **Extensión WGS84:** `[-68.769609, -22.732827, -57.795961, -10.815181]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficinas_segip2014/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_oficinas_segip2014) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_oficinas_segip2014`).
[^metadata]: Metadatos de geonode:oficinas_segip2014 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficinas_segip2014/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficinas_segip2014/datapackage.json`).
