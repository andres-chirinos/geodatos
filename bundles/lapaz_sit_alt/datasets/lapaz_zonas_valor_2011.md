---
type: "Dataset"
title: "Zonas de Valores 2011"
description: "Zonas tributarias o zonas de valor 2011, elaborado por al Unidad de Catastro, OMPD-DATC-UC"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_zonas_valor_2011"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_zonas_valor_2011)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_zonas_valor_2011/metadata.json"
    title: "Metadatos de lapaz:zonas_valor_2011 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_zonas_valor_2011/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Zonas de Valores 2011"
    alt_label:
      - "lapaz:zonas_valor_2011"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_zonas_valor_2011"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_zonas_valor_2011/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 162378
      sha256: "3fd10af884ca920f80e571f3464d83610bc2e8c2d0bab9e8da288ff89a937e1c"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_zonas_valor_2011/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 612491
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_zonas_valor_2011/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 90464
      sha256: "963539c2981399e37d92694fc2e89093711a908b1d9c07de846a8c1ec52bf47c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_zonas_valor_2011/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_zonas_valor_2011/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_zonas_valor_2011/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.17166, -16.608977, -67.933016, -16.259127]
---

# Zonas de Valores 2011

Zonas tributarias o zonas de valor 2011, elaborado por al Unidad de Catastro, OMPD-DATC-UC

## Ficha técnica

- **Capa original:** `lapaz:zonas_valor_2011`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_zonas_valor_2011`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_zonas_valor_2011)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 108
- **Extensión WGS84:** `[-68.17166, -16.608977, -67.933016, -16.259127]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_zonas_valor_2011/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_zonas_valor_2011) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_zonas_valor_2011`).
[^metadata]: Metadatos de lapaz:zonas_valor_2011 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_zonas_valor_2011/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_zonas_valor_2011/datapackage.json`).
