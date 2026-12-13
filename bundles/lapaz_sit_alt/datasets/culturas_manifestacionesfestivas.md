---
type: "Dataset"
title: "Manifestaciones Festivas"
description: "Mapa Cultural, Manifestaciones Festivas"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_culturas_manifestacionesfestivas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_culturas_manifestacionesfestivas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_manifestacionesfestivas/metadata.json"
    title: "Metadatos de culturas:manifestacionesFestivas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_manifestacionesfestivas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Manifestaciones Festivas"
    alt_label:
      - "culturas:manifestacionesFestivas"
      - "geodatosbolivia_lapaz_sit_alt_culturas_manifestacionesfestivas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_culturas_manifestacionesfestivas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 39006
      sha256: "a35fe08fea1971d9d89437568f93ac2a875e11ccf1bd2a2d79a3c5bbec326ce5"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_culturas_manifestacionesfestivas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 183456
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_culturas_manifestacionesfestivas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 43362
      sha256: "4aa1d07e06532217958c2a580d0ee6cff2745159cb06526943561e048e2a7737"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_manifestacionesfestivas/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_manifestacionesfestivas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_manifestacionesfestivas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.167735, -16.577139, -67.979639, -16.049557]
---

# Manifestaciones Festivas

Mapa Cultural, Manifestaciones Festivas

## Ficha técnica

- **Capa original:** `culturas:manifestacionesFestivas`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_culturas_manifestacionesfestivas`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_culturas_manifestacionesfestivas)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 248
- **Extensión WGS84:** `[-68.167735, -16.577139, -67.979639, -16.049557]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_manifestacionesfestivas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_culturas_manifestacionesfestivas) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_culturas_manifestacionesfestivas`).
[^metadata]: Metadatos de culturas:manifestacionesFestivas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_manifestacionesfestivas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_manifestacionesfestivas/datapackage.json`).
