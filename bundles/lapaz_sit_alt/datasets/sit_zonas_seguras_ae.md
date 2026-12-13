---
type: "Dataset"
title: "Zonas Seguras AE"
description: "Zonas Seguras Actividad Economica"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_zonas_seguras_ae"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_zonas_seguras_ae)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_zonas_seguras_ae/metadata.json"
    title: "Metadatos de sit:zonas_seguras_ae en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_zonas_seguras_ae/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Zonas Seguras AE"
    alt_label:
      - "sit:zonas_seguras_ae"
      - "geodatosbolivia_lapaz_sit_alt_sit_zonas_seguras_ae"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_zonas_seguras_ae/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6073
      sha256: "5509943b0195960a31729b5cbb9fc7c821c6ff3a202a33d110f954b8c5e17840"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_zonas_seguras_ae/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 12502
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_zonas_seguras_ae/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19281
      sha256: "e42217fee723318b6b583445e0e34e797d8d777e69466a644f017a526de7f4c8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_zonas_seguras_ae/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_zonas_seguras_ae/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_zonas_seguras_ae/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.152412, -16.547243, -68.068332, -16.474518]
---

# Zonas Seguras AE

Zonas Seguras Actividad Economica

## Ficha técnica

- **Capa original:** `sit:zonas_seguras_ae`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_zonas_seguras_ae`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_zonas_seguras_ae)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-68.152412, -16.547243, -68.068332, -16.474518]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_zonas_seguras_ae/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_zonas_seguras_ae) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_zonas_seguras_ae`).
[^metadata]: Metadatos de sit:zonas_seguras_ae en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_zonas_seguras_ae/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_zonas_seguras_ae/datapackage.json`).
