---
type: "Dataset"
title: "Gestion Propia Tramite Punto"
description: "Capa vectorial catastro:tramitepunto de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_tramitepunto"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_catastro_tramitepunto)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_tramitepunto/metadata.json"
    title: "Metadatos de catastro:tramitepunto en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_tramitepunto/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Gestion Propia Tramite Punto"
    alt_label:
      - "catastro:tramitepunto"
      - "geodatosbolivia_lapaz_sit_alt_catastro_tramitepunto"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_tramitepunto/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2250528
      sha256: "30583dedeeaba0325cf43cd9ef367f91965697399eb155fa62de64790323258d"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_tramitepunto/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11742403
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_tramitepunto/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 689015
      sha256: "364773a6aca2cde9873fdeac50c10247720589ccd7c583e9da2da1dbb66fbe67"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_tramitepunto/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_tramitepunto/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_tramitepunto/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170855, -16.600288, -68.011836, -16.429044]
---

# Gestion Propia Tramite Punto

Capa vectorial catastro:tramitepunto de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `catastro:tramitepunto`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_catastro_tramitepunto`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_tramitepunto)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 48668
- **Extensión WGS84:** `[-68.170855, -16.600288, -68.011836, -16.429044]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_tramitepunto/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_catastro_tramitepunto) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_tramitepunto`).
[^metadata]: Metadatos de catastro:tramitepunto en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_tramitepunto/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_tramitepunto/datapackage.json`).
