---
type: "Dataset"
title: "lev_poligono"
description: "Capa vectorial uatg:lev_poligono de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_uatg_lev_poligono"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_uatg_lev_poligono)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/uatg_lev_poligono/metadata.json"
    title: "Metadatos de uatg:lev_poligono en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/uatg_lev_poligono/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "lev_poligono"
    alt_label:
      - "uatg:lev_poligono"
      - "geodatosbolivia_lapaz_sit_alt_uatg_lev_poligono"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_uatg_lev_poligono/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3245374
      sha256: "effd96ab0158df9650a79b340bf82854cd0a904dc6c3b568e50231c5f11322b6"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_uatg_lev_poligono/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 16338460
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_uatg_lev_poligono/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1364361
      sha256: "a24cfb908716453a57ca11f4229ab44e2773a765f3d257087b4f8f5ff71d807e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/uatg_lev_poligono/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/uatg_lev_poligono/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/uatg_lev_poligono/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.168282, -16.582182, -68.035045, -16.435348]
---

# lev_poligono

Capa vectorial uatg:lev_poligono de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `uatg:lev_poligono`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_uatg_lev_poligono`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_uatg_lev_poligono)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 33917
- **Extensión WGS84:** `[-68.168282, -16.582182, -68.035045, -16.435348]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/uatg_lev_poligono/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_uatg_lev_poligono) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_uatg_lev_poligono`).
[^metadata]: Metadatos de uatg:lev_poligono en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/uatg_lev_poligono/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/uatg_lev_poligono/datapackage.json`).
