---
type: "Dataset"
title: "tblCoordenadaCarpetaGeomConcesiones"
description: "Capa vectorial lapaz:tblCoordenadaCarpetaGeomConcesiones de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit_alt"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_tblcoordenadacarpetageomconcesiones"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_tblcoordenadacarpetageomconcesiones)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_tblcoordenadacarpetageomconcesiones/metadata.json"
    title: "Metadatos de lapaz:tblCoordenadaCarpetaGeomConcesiones en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_tblcoordenadacarpetageomconcesiones/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "tblCoordenadaCarpetaGeomConcesiones"
    alt_label:
      - "lapaz:tblCoordenadaCarpetaGeomConcesiones"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_tblcoordenadacarpetageomconcesiones"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_tblcoordenadacarpetageomconcesiones/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3994
      sha256: "6977f51ebbc5034cc1b7ef03a4ee1d94e57ae66edd9666729420f0d3652132b9"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_tblcoordenadacarpetageomconcesiones/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7275
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_tblcoordenadacarpetageomconcesiones/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18120
      sha256: "17b51d1d67bf17093f79607a22273fcd7def590fc7a0bae0c8e0209a3907ab81"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit_alt.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_tblcoordenadacarpetageomconcesiones/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_tblcoordenadacarpetageomconcesiones/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_tblcoordenadacarpetageomconcesiones/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.134945, -16.561764, -68.077502, -16.494329]
---

# tblCoordenadaCarpetaGeomConcesiones

Capa vectorial lapaz:tblCoordenadaCarpetaGeomConcesiones de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `lapaz:tblCoordenadaCarpetaGeomConcesiones`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_tblcoordenadacarpetageomconcesiones`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_tblcoordenadacarpetageomconcesiones)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 11
- **Extensión WGS84:** `[-68.134945, -16.561764, -68.077502, -16.494329]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_tblcoordenadacarpetageomconcesiones/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_tblcoordenadacarpetageomconcesiones) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_tblcoordenadacarpetageomconcesiones`).
[^metadata]: Metadatos de lapaz:tblCoordenadaCarpetaGeomConcesiones en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_tblcoordenadacarpetageomconcesiones/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_tblcoordenadacarpetageomconcesiones/datapackage.json`).
