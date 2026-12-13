---
type: "Dataset"
title: "Entidades Financieras"
description: "Capa vectorial sit:entidadesfinancieras de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_entidadesfinancieras"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_entidadesfinancieras)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_entidadesfinancieras/metadata.json"
    title: "Metadatos de sit:entidadesfinancieras en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_entidadesfinancieras/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Entidades Financieras"
    alt_label:
      - "sit:entidadesfinancieras"
      - "geodatosbolivia_lapaz_sit_alt_sit_entidadesfinancieras"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_entidadesfinancieras/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 65343
      sha256: "f305125d3eee927b0e89c3d6ded4519d01baf59a6ed7884c423b4e9f2afae309"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_entidadesfinancieras/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 566496
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_entidadesfinancieras/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 38742
      sha256: "c471d22b6dc3981f1fb29988e5c5662ebdceb045a73594c61fcd7a447ea4402b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_entidadesfinancieras/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_entidadesfinancieras/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_entidadesfinancieras/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.167617, -16.570216, -68.047074, -16.465644]
---

# Entidades Financieras

Capa vectorial sit:entidadesfinancieras de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:entidadesfinancieras`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_entidadesfinancieras`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_entidadesfinancieras)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 779
- **Extensión WGS84:** `[-68.167617, -16.570216, -68.047074, -16.465644]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_entidadesfinancieras/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_entidadesfinancieras) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_entidadesfinancieras`).
[^metadata]: Metadatos de sit:entidadesfinancieras en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_entidadesfinancieras/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_entidadesfinancieras/datapackage.json`).
