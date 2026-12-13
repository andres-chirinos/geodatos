---
type: "Dataset"
title: "Deforestación"
description: "Deforestación en el Municipio de La Paz, periodos 2000, 2012 al 2018, Ministerio de Medio Ambiente y Agua, Dirección General de Gestión y Desarrollo Forestal, OTCA 2018."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_deforestacion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_deforestacion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_deforestacion/metadata.json"
    title: "Metadatos de lapaz:deforestacion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_deforestacion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Deforestación"
    alt_label:
      - "lapaz:deforestacion"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_deforestacion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_deforestacion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1272831
      sha256: "29b18779a6b31a44f53d75fd37577a0e892a9f55edf0c734559ae28a7fd712fa"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_deforestacion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5611129
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_deforestacion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 657690
      sha256: "24d43b49a912c99b24c9ca97085ee39d0375379f35f81d5b3bca9fc791d42512"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_deforestacion/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_deforestacion/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_deforestacion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.179666, -16.602819, -67.623439, -15.496734]
---

# Deforestación

Deforestación en el Municipio de La Paz, periodos 2000, 2012 al 2018, Ministerio de Medio Ambiente y Agua, Dirección General de Gestión y Desarrollo Forestal, OTCA 2018.

## Ficha técnica

- **Capa original:** `lapaz:deforestacion`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_deforestacion`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_deforestacion)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-68.179666, -16.602819, -67.623439, -15.496734]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_deforestacion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_deforestacion) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_deforestacion`).
[^metadata]: Metadatos de lapaz:deforestacion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_deforestacion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_deforestacion/datapackage.json`).
