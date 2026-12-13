---
type: "Dataset"
title: "PDC Cuenca Alta del río La Paz - Red Víal"
description: "Este mapa muestra el conjunto de caminos que estructuran el territorio boliviano, información consensuada con la Administradora Boliviana de Carreteras en la sección de cartografía del Instituto Geográfico Militar – IGM Bolivia. Este dato fue obtenido de su geoportal del Ministerio de Medio Ambient…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_red_vial"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_red_vial)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_vial/metadata.json"
    title: "Metadatos de geonode:red_vial en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_vial/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "PDC Cuenca Alta del río La Paz - Red Víal"
    alt_label:
      - "geonode:red_vial"
      - "geodatosbolivia_presidencia_geobolivia_geonode_red_vial"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_red_vial/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3978897
      sha256: "b1965bca778068086cf4c4f683eb4e7316dc9de88d3e46475b8d27c855b2d65d"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_red_vial/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9350588
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_red_vial/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 382641
      sha256: "5b98f985475ba4c00ea057993e57d45d5e63b7721c7d5a5246f5f17ab99261df"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_vial/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_vial/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_vial/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.194077, -16.8275, -67.6625, -16.329789]
---

# PDC Cuenca Alta del río La Paz - Red Víal

Este mapa muestra el conjunto de caminos que estructuran el territorio boliviano, información consensuada con la Administradora Boliviana de Carreteras en la sección de cartografía del Instituto Geográfico Militar – IGM Bolivia. Este dato fue obtenido de su geoportal del Ministerio de Medio Ambiente y Agua en fecha septiembre del 2022.

## Ficha técnica

- **Capa original:** `geonode:red_vial`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_red_vial`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_red_vial)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 534
- **Extensión WGS84:** `[-68.194077, -16.8275, -67.6625, -16.329789]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_vial/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_red_vial) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_red_vial`).
[^metadata]: Metadatos de geonode:red_vial en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_vial/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_vial/datapackage.json`).
