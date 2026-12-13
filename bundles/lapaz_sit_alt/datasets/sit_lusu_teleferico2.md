---
type: "Dataset"
title: "LUSU Líneas Teleférico"
description: "Líneas del Teleférico, actualizado al año 2017."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_lusu_teleferico2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_lusu_teleferico2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lusu_teleferico2/metadata.json"
    title: "Metadatos de sit:lusu_teleferico2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lusu_teleferico2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "LUSU Líneas Teleférico"
    alt_label:
      - "sit:lusu_teleferico2"
      - "geodatosbolivia_lapaz_sit_alt_sit_lusu_teleferico2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_lusu_teleferico2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4870
      sha256: "95a5d783c400e2e762da718cde76f816504bba2c33fcc8b802b620286ceb8add"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_lusu_teleferico2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 16343
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_lusu_teleferico2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21629
      sha256: "97d30487c5ffdba91697f0c5048e0b56b7962e6293a29ee37bb427bd56274488"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lusu_teleferico2/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lusu_teleferico2/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lusu_teleferico2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.164533, -16.539576, -68.057365, -16.484458]
---

# LUSU Líneas Teleférico

Líneas del Teleférico, actualizado al año 2017.

## Ficha técnica

- **Capa original:** `sit:lusu_teleferico2`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_lusu_teleferico2`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_lusu_teleferico2)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 64
- **Extensión WGS84:** `[-68.164533, -16.539576, -68.057365, -16.484458]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lusu_teleferico2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_lusu_teleferico2) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_lusu_teleferico2`).
[^metadata]: Metadatos de sit:lusu_teleferico2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lusu_teleferico2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lusu_teleferico2/datapackage.json`).
