---
type: "Dataset"
title: "catastro lotes al 09 sep 2014"
description: "Estado de los predios deslindados en catastro antes de la Implementación de la Reingenieria, a fecha 9 de septiembre de 2014"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_lotes09092014"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_catastro_lotes09092014)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_lotes09092014/metadata.json"
    title: "Metadatos de catastro:lotes09092014 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_lotes09092014/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "catastro lotes al 09 sep 2014"
    alt_label:
      - "catastro:lotes09092014"
      - "geodatosbolivia_lapaz_sit_alt_catastro_lotes09092014"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_lotes09092014/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 15490518
      sha256: "cc1a4cba8d0641fcf965481b92d18d76a927958caf6cdb5d29267d663a0933bf"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_lotes09092014/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 85114285
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_lotes09092014/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 3508415
      sha256: "8dddd8c12ca43f192c49317e3aaa54b087da38a5bb4901a6bc1b760d603666f7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_lotes09092014/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_lotes09092014/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_lotes09092014/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170934, -16.603304, -67.726345, -15.861864]
---

# catastro lotes al 09 sep 2014

Estado de los predios deslindados en catastro antes de la Implementación de la Reingenieria, a fecha 9 de septiembre de 2014

## Ficha técnica

- **Capa original:** `catastro:lotes09092014`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_catastro_lotes09092014`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_lotes09092014)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 71468
- **Extensión WGS84:** `[-68.170934, -16.603304, -67.726345, -15.861864]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_lotes09092014/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_catastro_lotes09092014) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_lotes09092014`).
[^metadata]: Metadatos de catastro:lotes09092014 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_lotes09092014/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_lotes09092014/datapackage.json`).
