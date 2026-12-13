---
type: "Dataset"
title: "Numero Puertas"
description: "Direcciones o números de puertas, obtenido a partir de registros catastrales, números de inmueble, otras fuentes."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_sit_numeropuertas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_numeropuertas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_numeropuertas/metadata.json"
    title: "Metadatos de sit:numeropuertas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_numeropuertas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Numero Puertas"
    alt_label:
      - "sit:numeropuertas"
      - "geodatosbolivia_lapaz_sit_sit_numeropuertas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_numeropuertas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 195634
      sha256: "6cdc00941bc11a662b865c94f593f51563fc5e96b9b60c88fc63769f602c1afe"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_numeropuertas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1729444
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_numeropuertas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 119228
      sha256: "d524cf264f6742462a544feb718edf6847c9e1bb38193f3cde69a0b91c778e2e"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_numeropuertas/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_numeropuertas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_numeropuertas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.1517, -16.546636, -68.04927, -16.499854]
---

# Numero Puertas

Direcciones o números de puertas, obtenido a partir de registros catastrales, números de inmueble, otras fuentes.

## Ficha técnica

- **Capa original:** `sit:numeropuertas`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_sit_numeropuertas`](https://archive.org/details/geodatosbolivia_lapaz_sit_sit_numeropuertas)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5000
- **Extensión WGS84:** `[-68.1517, -16.546636, -68.04927, -16.499854]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_numeropuertas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_numeropuertas) (`https://archive.org/details/geodatosbolivia_lapaz_sit_sit_numeropuertas`).
[^metadata]: Metadatos de sit:numeropuertas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_numeropuertas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_numeropuertas/datapackage.json`).
