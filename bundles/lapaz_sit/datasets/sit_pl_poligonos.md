---
type: "Dataset"
title: "Planimetria Polígonos"
description: "Capa vectorial sit:pl_poligonos de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_sit_pl_poligonos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_pl_poligonos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_pl_poligonos/metadata.json"
    title: "Metadatos de sit:pl_poligonos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_pl_poligonos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Planimetria Polígonos"
    alt_label:
      - "sit:pl_poligonos"
      - "geodatosbolivia_lapaz_sit_sit_pl_poligonos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_pl_poligonos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1808647
      sha256: "2521499c1c1a971ef7de2ab6e499f7fa1e51a1b082b5594f28139193f70667b0"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_pl_poligonos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8087831
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_pl_poligonos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 353983
      sha256: "6fd47adbb204592de8652cb18509ed2c26b8bd2733a790a77ebe98004efe2145"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_pl_poligonos/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_pl_poligonos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_pl_poligonos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170909, -16.567669, -68.030464, -16.436781]
---

# Planimetria Polígonos

Capa vectorial sit:pl_poligonos de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:pl_poligonos`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_sit_pl_poligonos`](https://archive.org/details/geodatosbolivia_lapaz_sit_sit_pl_poligonos)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5000
- **Extensión WGS84:** `[-68.170909, -16.567669, -68.030464, -16.436781]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_pl_poligonos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_pl_poligonos) (`https://archive.org/details/geodatosbolivia_lapaz_sit_sit_pl_poligonos`).
[^metadata]: Metadatos de sit:pl_poligonos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_pl_poligonos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_pl_poligonos/datapackage.json`).
