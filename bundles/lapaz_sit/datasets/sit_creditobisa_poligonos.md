---
type: "Dataset"
title: "SIM Credito BISA poligonos"
description: "Capa vectorial sit:creditobisa_poligonos de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_sit_creditobisa_poligonos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_creditobisa_poligonos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_creditobisa_poligonos/metadata.json"
    title: "Metadatos de sit:creditobisa_poligonos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_creditobisa_poligonos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "SIM Credito BISA poligonos"
    alt_label:
      - "sit:creditobisa_poligonos"
      - "geodatosbolivia_lapaz_sit_sit_creditobisa_poligonos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_creditobisa_poligonos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7784
      sha256: "d7aeafb2e0759d89184855a8402e1a6e3f6b53b113257a0e5452789aeef8427d"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_creditobisa_poligonos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9649
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_creditobisa_poligonos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20063
      sha256: "456b0d1fc22c3d942011598db4e70018736bd8157f7db8ad85dd3aa50c976e63"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_creditobisa_poligonos/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_creditobisa_poligonos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_creditobisa_poligonos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.139966, -16.533923, -68.065616, -16.519726]
---

# SIM Credito BISA poligonos

Capa vectorial sit:creditobisa_poligonos de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:creditobisa_poligonos`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_sit_creditobisa_poligonos`](https://archive.org/details/geodatosbolivia_lapaz_sit_sit_creditobisa_poligonos)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 10
- **Extensión WGS84:** `[-68.139966, -16.533923, -68.065616, -16.519726]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_creditobisa_poligonos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_creditobisa_poligonos) (`https://archive.org/details/geodatosbolivia_lapaz_sit_sit_creditobisa_poligonos`).
[^metadata]: Metadatos de sit:creditobisa_poligonos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_creditobisa_poligonos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_creditobisa_poligonos/datapackage.json`).
