---
type: "Dataset"
title: "vwcatastrogesprosectorProy"
description: "Capa vectorial catastro:vwcatastrogesprosectorProy de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_vwcatastrogesprosectorproy"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_catastro_vwcatastrogesprosectorproy)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_vwcatastrogesprosectorproy/metadata.json"
    title: "Metadatos de catastro:vwcatastrogesprosectorProy en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_vwcatastrogesprosectorproy/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "vwcatastrogesprosectorProy"
    alt_label:
      - "catastro:vwcatastrogesprosectorProy"
      - "geodatosbolivia_lapaz_sit_alt_catastro_vwcatastrogesprosectorproy"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_vwcatastrogesprosectorproy/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 43341
      sha256: "e1f653666b7815a8df021939f7d3f241276d3cd08a66d9cdbc1bdb4da54a49c2"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_vwcatastrogesprosectorproy/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 172058
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_vwcatastrogesprosectorproy/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 47315
      sha256: "606834e3bc23e5e32fb0020ddaa5a1631e851ed8dae3aa0b4fb8cdf8b3397048"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_vwcatastrogesprosectorproy/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_vwcatastrogesprosectorproy/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_vwcatastrogesprosectorproy/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170932, -16.546843, -68.026499, -16.442802]
---

# vwcatastrogesprosectorProy

Capa vectorial catastro:vwcatastrogesprosectorProy de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `catastro:vwcatastrogesprosectorProy`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_catastro_vwcatastrogesprosectorproy`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_vwcatastrogesprosectorproy)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 230
- **Extensión WGS84:** `[-68.170932, -16.546843, -68.026499, -16.442802]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_vwcatastrogesprosectorproy/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_catastro_vwcatastrogesprosectorproy) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_vwcatastrogesprosectorproy`).
[^metadata]: Metadatos de catastro:vwcatastrogesprosectorProy en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_vwcatastrogesprosectorproy/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_vwcatastrogesprosectorproy/datapackage.json`).
