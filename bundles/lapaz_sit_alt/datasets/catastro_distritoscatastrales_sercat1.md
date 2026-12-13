---
type: "Dataset"
title: "Distritos Catastrales SERCAT v1"
description: "Distritos Catastrales Migrados del SERCAT v1. Migrado el año 2012 al SERCAT v2 del SIT"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_distritoscatastrales_sercat1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_catastro_distritoscatastrales_sercat1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_distritoscatastrales_sercat1/metadata.json"
    title: "Metadatos de catastro:distritoscatastrales_sercat1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_distritoscatastrales_sercat1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Distritos Catastrales SERCAT v1"
    alt_label:
      - "catastro:distritoscatastrales_sercat1"
      - "geodatosbolivia_lapaz_sit_alt_catastro_distritoscatastrales_sercat1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_distritoscatastrales_sercat1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 92972
      sha256: "bfb5e04b3a2b71d970318586244f3285b25a4d166a39e5ca85751ee23601d0e0"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_distritoscatastrales_sercat1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 338871
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_distritoscatastrales_sercat1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 50686
      sha256: "666229aaf4936a629e33d3615397245445464f65e383e84d4db7ad3921eb06b7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_distritoscatastrales_sercat1/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_distritoscatastrales_sercat1/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_distritoscatastrales_sercat1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.243076, -16.609218, -67.648913, -15.810764]
---

# Distritos Catastrales SERCAT v1

Distritos Catastrales Migrados del SERCAT v1. Migrado el año 2012 al SERCAT v2 del SIT

## Ficha técnica

- **Capa original:** `catastro:distritoscatastrales_sercat1`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_catastro_distritoscatastrales_sercat1`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_distritoscatastrales_sercat1)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 43
- **Extensión WGS84:** `[-68.243076, -16.609218, -67.648913, -15.810764]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_distritoscatastrales_sercat1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_catastro_distritoscatastrales_sercat1) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_distritoscatastrales_sercat1`).
[^metadata]: Metadatos de catastro:distritoscatastrales_sercat1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_distritoscatastrales_sercat1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_distritoscatastrales_sercat1/datapackage.json`).
