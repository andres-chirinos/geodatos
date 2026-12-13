---
type: "Dataset"
title: "Pendiente Vias Catastro"
description: "Pendiente de Vias Catastro, SMM-DPVTA"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_movilidad_viaspendiente"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_movilidad_viaspendiente)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/movilidad_viaspendiente/metadata.json"
    title: "Metadatos de movilidad:viaspendiente en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/movilidad_viaspendiente/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Pendiente Vias Catastro"
    alt_label:
      - "movilidad:viaspendiente"
      - "geodatosbolivia_lapaz_sit_movilidad_viaspendiente"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_movilidad_viaspendiente/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 570656
      sha256: "bc344b4818e6ee9eb704416b34b5b752a5cf5891844dffec68e846d63d267a15"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_movilidad_viaspendiente/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2609073
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_movilidad_viaspendiente/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 255419
      sha256: "9f6e27262a97ca7e4d184992f86c79137e5ce04402bfb42ba67de50a94e89965"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/movilidad_viaspendiente/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/movilidad_viaspendiente/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/movilidad_viaspendiente/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170681, -16.601502, -68.031395, -16.434831]
---

# Pendiente Vias Catastro

Pendiente de Vias Catastro, SMM-DPVTA

## Ficha técnica

- **Capa original:** `movilidad:viaspendiente`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_movilidad_viaspendiente`](https://archive.org/details/geodatosbolivia_lapaz_sit_movilidad_viaspendiente)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5000
- **Extensión WGS84:** `[-68.170681, -16.601502, -68.031395, -16.434831]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/movilidad_viaspendiente/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_movilidad_viaspendiente) (`https://archive.org/details/geodatosbolivia_lapaz_sit_movilidad_viaspendiente`).
[^metadata]: Metadatos de movilidad:viaspendiente en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/movilidad_viaspendiente/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/movilidad_viaspendiente/datapackage.json`).
