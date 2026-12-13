---
type: "Dataset"
title: "Hidrantes"
description: "Hidrantes de la ciudad de La Paz, EPSAS."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_hidrantes"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_hidrantes)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_hidrantes/metadata.json"
    title: "Metadatos de sit:hidrantes en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_hidrantes/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Hidrantes"
    alt_label:
      - "sit:hidrantes"
      - "geodatosbolivia_lapaz_sit_alt_sit_hidrantes"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_hidrantes/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10418
      sha256: "0f1a0f55ddc534c571568e42cc41d33875899ba4cb6c9bbf36980759a4e68243"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_hidrantes/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 37204
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_hidrantes/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23021
      sha256: "86f04d0047eb872889c7a01425f43539f5040def4f7862fd6e46fd61490e1583"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_hidrantes/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_hidrantes/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_hidrantes/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.150921, -16.587889, -68.036501, -16.453971]
---

# Hidrantes

Hidrantes de la ciudad de La Paz, EPSAS.

## Ficha técnica

- **Capa original:** `sit:hidrantes`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_hidrantes`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_hidrantes)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 100
- **Extensión WGS84:** `[-68.150921, -16.587889, -68.036501, -16.453971]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_hidrantes/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_hidrantes) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_hidrantes`).
[^metadata]: Metadatos de sit:hidrantes en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_hidrantes/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_hidrantes/datapackage.json`).
