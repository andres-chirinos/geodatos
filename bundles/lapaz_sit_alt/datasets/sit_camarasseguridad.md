---
type: "Dataset"
title: "Camaras de Seguridad Ciudadana"
description: "Capa vectorial sit:camarasseguridad de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_camarasseguridad"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_camarasseguridad)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_camarasseguridad/metadata.json"
    title: "Metadatos de sit:camarasseguridad en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_camarasseguridad/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Camaras de Seguridad Ciudadana"
    alt_label:
      - "sit:camarasseguridad"
      - "geodatosbolivia_lapaz_sit_alt_sit_camarasseguridad"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_camarasseguridad/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 45961
      sha256: "dbcefce66736e1049937fcdbed10ad1cad15d91c35781a74662d49e9ca7da270"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_camarasseguridad/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 281456
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_camarasseguridad/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 36421
      sha256: "c8b7fb78fa1ecf6e25111892fd17f03e5c0f1e896bf07a6400c11e6a31b776b0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_camarasseguridad/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_camarasseguridad/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_camarasseguridad/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.169118, -16.57014, -68.044552, -16.456994]
---

# Camaras de Seguridad Ciudadana

Capa vectorial sit:camarasseguridad de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:camarasseguridad`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_camarasseguridad`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_camarasseguridad)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 726
- **Extensión WGS84:** `[-68.169118, -16.57014, -68.044552, -16.456994]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_camarasseguridad/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_camarasseguridad) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_camarasseguridad`).
[^metadata]: Metadatos de sit:camarasseguridad en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_camarasseguridad/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_camarasseguridad/datapackage.json`).
