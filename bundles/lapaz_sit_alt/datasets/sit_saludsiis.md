---
type: "Dataset"
title: "Establecimientos de Salud SIIS"
description: "Capa vectorial sit:saludsiis de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_saludsiis"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_saludsiis)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_saludsiis/metadata.json"
    title: "Metadatos de sit:saludsiis en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_saludsiis/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Establecimientos de Salud SIIS"
    alt_label:
      - "sit:saludsiis"
      - "geodatosbolivia_lapaz_sit_alt_sit_saludsiis"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_saludsiis/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9910
      sha256: "8580ba5aecdf55cd9b9656871051618004144b183f6ff855c3cdd3c5dae93bb0"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_saludsiis/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 31492
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_saludsiis/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20544
      sha256: "32ecc685cad2ef9da871faedf5912f9b591313471f7c20724b3531458d1e286f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_saludsiis/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_saludsiis/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_saludsiis/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.164868, -16.569306, -67.668772, -15.766329]
---

# Establecimientos de Salud SIIS

Capa vectorial sit:saludsiis de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:saludsiis`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_saludsiis`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_saludsiis)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 66
- **Extensión WGS84:** `[-68.164868, -16.569306, -67.668772, -15.766329]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_saludsiis/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_saludsiis) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_saludsiis`).
[^metadata]: Metadatos de sit:saludsiis en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_saludsiis/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_saludsiis/datapackage.json`).
