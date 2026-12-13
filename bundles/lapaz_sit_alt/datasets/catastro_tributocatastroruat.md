---
type: "Dataset"
title: "Catastro y RUAT 2"
description: "Capa vectorial catastro:TributoCatastroRuat de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_tributocatastroruat"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_catastro_tributocatastroruat)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_tributocatastroruat/metadata.json"
    title: "Metadatos de catastro:TributoCatastroRuat en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_tributocatastroruat/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Catastro y RUAT 2"
    alt_label:
      - "catastro:TributoCatastroRuat"
      - "geodatosbolivia_lapaz_sit_alt_catastro_tributocatastroruat"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_tributocatastroruat/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5238381
      sha256: "ea57caf9e5b1dccef7d5152b44af113667938a3242c415d60e803f71b69c6854"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_tributocatastroruat/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 55299451
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_tributocatastroruat/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1932695
      sha256: "5c812ce928271a8fd51a8dadfc6c09645197b64f009fb09e4e037be80557a1ed"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_tributocatastroruat/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_tributocatastroruat/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_tributocatastroruat/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170894, -16.607845, -68.017059, -16.287241]
---

# Catastro y RUAT 2

Capa vectorial catastro:TributoCatastroRuat de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `catastro:TributoCatastroRuat`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_catastro_tributocatastroruat`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_tributocatastroruat)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 100000
- **Extensión WGS84:** `[-68.170894, -16.607845, -68.017059, -16.287241]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_tributocatastroruat/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_catastro_tributocatastroruat) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_tributocatastroruat`).
[^metadata]: Metadatos de catastro:TributoCatastroRuat en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_tributocatastroruat/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_tributocatastroruat/datapackage.json`).
