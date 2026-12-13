---
type: "Dataset"
title: "Tramites Territorio"
description: "Capa vectorial territorio:tramitesTerritorio de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_territorio_tramitesterritorio"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_territorio_tramitesterritorio)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/territorio_tramitesterritorio/metadata.json"
    title: "Metadatos de territorio:tramitesTerritorio en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/territorio_tramitesterritorio/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Tramites Territorio"
    alt_label:
      - "territorio:tramitesTerritorio"
      - "geodatosbolivia_lapaz_sit_alt_territorio_tramitesterritorio"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_territorio_tramitesterritorio/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1486266
      sha256: "7e9bf4f69deacdb375d15435f8c281736ee52e735f77efbb48e04f614b1d36c9"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_territorio_tramitesterritorio/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 28916160
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_territorio_tramitesterritorio/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 439854
      sha256: "a083b24a639c751629976b2efd350e97cab5d02791a57b5efcc8d093753400bf"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/territorio_tramitesterritorio/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/territorio_tramitesterritorio/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/territorio_tramitesterritorio/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170706, -16.59746, -68.025159, -16.43763]
---

# Tramites Territorio

Capa vectorial territorio:tramitesTerritorio de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `territorio:tramitesTerritorio`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_territorio_tramitesterritorio`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_territorio_tramitesterritorio)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 37795
- **Extensión WGS84:** `[-68.170706, -16.59746, -68.025159, -16.43763]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/territorio_tramitesterritorio/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_territorio_tramitesterritorio) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_territorio_tramitesterritorio`).
[^metadata]: Metadatos de territorio:tramitesTerritorio en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/territorio_tramitesterritorio/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/territorio_tramitesterritorio/datapackage.json`).
