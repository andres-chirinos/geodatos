---
type: "Dataset"
title: "OTBs Urbano"
description: "Organizaciones Territoriales de Base, Area urbana del Municipio de La Paz"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_otbdpe"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_otbdpe)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_otbdpe/metadata.json"
    title: "Metadatos de sit:otbdpe en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_otbdpe/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "OTBs Urbano"
    alt_label:
      - "sit:otbdpe"
      - "geodatosbolivia_lapaz_sit_alt_sit_otbdpe"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_otbdpe/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 412178
      sha256: "ff3995eef0a7fea7ca503f46fb21d32c7c77167840b9b451e086b9e6f9c8d324"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_otbdpe/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1406898
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_otbdpe/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 300516
      sha256: "4c74d749855ffb2821e49b33e196eba3e3a079f15af3c5d3eea13b7c76a9b7e5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_otbdpe/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_otbdpe/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_otbdpe/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.17166, -16.61701, -68.01973, -16.42464]
---

# OTBs Urbano

Organizaciones Territoriales de Base, Area urbana del Municipio de La Paz

## Ficha técnica

- **Capa original:** `sit:otbdpe`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_otbdpe`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_otbdpe)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 609
- **Extensión WGS84:** `[-68.17166, -16.61701, -68.01973, -16.42464]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_otbdpe/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_otbdpe) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_otbdpe`).
[^metadata]: Metadatos de sit:otbdpe en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_otbdpe/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_otbdpe/datapackage.json`).
