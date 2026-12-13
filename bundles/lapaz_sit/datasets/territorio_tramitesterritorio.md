---
type: "Dataset"
title: "Tramites Territorio"
description: "Capa vectorial territorio:tramitesTerritorio de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_territorio_tramitesterritorio"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_territorio_tramitesterritorio)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/territorio_tramitesterritorio/metadata.json"
    title: "Metadatos de territorio:tramitesTerritorio en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/territorio_tramitesterritorio/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Tramites Territorio"
    alt_label:
      - "territorio:tramitesTerritorio"
      - "geodatosbolivia_lapaz_sit_territorio_tramitesterritorio"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_territorio_tramitesterritorio/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 194570
      sha256: "f49abaf8e3ff958c8b28ebe34951742736c833a2ede59067c978ac28f5988c88"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_territorio_tramitesterritorio/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3117196
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_territorio_tramitesterritorio/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 93108
      sha256: "0283a66c01b672cafb527cf3f0a18b78a0cf2230283c30e6d1aa1871c1e8b20c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/territorio_tramitesterritorio/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/territorio_tramitesterritorio/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/territorio_tramitesterritorio/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170339, -16.569908, -68.03134, -16.441255]
---

# Tramites Territorio

Capa vectorial territorio:tramitesTerritorio de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `territorio:tramitesTerritorio`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_territorio_tramitesterritorio`](https://archive.org/details/geodatosbolivia_lapaz_sit_territorio_tramitesterritorio)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5000
- **Extensión WGS84:** `[-68.170339, -16.569908, -68.03134, -16.441255]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/territorio_tramitesterritorio/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_territorio_tramitesterritorio) (`https://archive.org/details/geodatosbolivia_lapaz_sit_territorio_tramitesterritorio`).
[^metadata]: Metadatos de territorio:tramitesTerritorio en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/territorio_tramitesterritorio/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/territorio_tramitesterritorio/datapackage.json`).
