---
type: "Dataset"
title: "Estaciones de servicios"
description: "Estaciones de servicio, gasolineras, gnv"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_estacionesservicio"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_estacionesservicio)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_estacionesservicio/metadata.json"
    title: "Metadatos de sit:estacionesservicio en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_estacionesservicio/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Estaciones de servicios"
    alt_label:
      - "sit:estacionesservicio"
      - "geodatosbolivia_lapaz_sit_alt_sit_estacionesservicio"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_estacionesservicio/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5172
      sha256: "4852adac0a9675f6b164a581f1b26c0ac4f0239b237a8008af5252c7921a3352"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_estacionesservicio/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10704
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_estacionesservicio/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20996
      sha256: "e8cd87cbc63a575d8c56f5c91f9b6419af189bd35ae0ce3141b71870a74d4f25"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_estacionesservicio/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_estacionesservicio/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_estacionesservicio/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.152336, -16.600852, -68.057019, -16.4292]
---

# Estaciones de servicios

Estaciones de servicio, gasolineras, gnv

## Ficha técnica

- **Capa original:** `sit:estacionesservicio`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_estacionesservicio`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_estacionesservicio)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 34
- **Extensión WGS84:** `[-68.152336, -16.600852, -68.057019, -16.4292]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_estacionesservicio/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_estacionesservicio) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_estacionesservicio`).
[^metadata]: Metadatos de sit:estacionesservicio en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_estacionesservicio/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_estacionesservicio/datapackage.json`).
