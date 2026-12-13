---
type: "Dataset"
title: "planimetriavigente"
description: "Capa vectorial archivo:planimetrias de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_archivo_planimetrias"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_archivo_planimetrias)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/archivo_planimetrias/metadata.json"
    title: "Metadatos de archivo:planimetrias en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/archivo_planimetrias/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "planimetriavigente"
    alt_label:
      - "archivo:planimetrias"
      - "geodatosbolivia_lapaz_sit_alt_archivo_planimetrias"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_archivo_planimetrias/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2443394
      sha256: "6cb2b6cba94b9a6207583d154f5b323128a609344831eaf1be40cf093e8be9a2"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_archivo_planimetrias/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8274371
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_archivo_planimetrias/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 387197
      sha256: "f783451054ee47955a4195e75b3e12f375b5bd9eba45bbf0ef39e1f4b86a33de"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/archivo_planimetrias/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/archivo_planimetrias/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/archivo_planimetrias/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.171093, -16.645158, -68.018836, -16.430427]
---

# planimetriavigente

Capa vectorial archivo:planimetrias de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `archivo:planimetrias`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_archivo_planimetrias`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_archivo_planimetrias)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 662
- **Extensión WGS84:** `[-68.171093, -16.645158, -68.018836, -16.430427]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/archivo_planimetrias/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_archivo_planimetrias) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_archivo_planimetrias`).
[^metadata]: Metadatos de archivo:planimetrias en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/archivo_planimetrias/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/archivo_planimetrias/datapackage.json`).
