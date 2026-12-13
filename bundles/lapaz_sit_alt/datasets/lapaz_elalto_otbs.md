---
type: "Dataset"
title: "OTBs El Alto"
description: "Capa vectorial lapaz:elalto_otbs de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_elalto_otbs"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_elalto_otbs)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_elalto_otbs/metadata.json"
    title: "Metadatos de lapaz:elalto_otbs en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_elalto_otbs/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "OTBs El Alto"
    alt_label:
      - "lapaz:elalto_otbs"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_elalto_otbs"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_elalto_otbs/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 87284
      sha256: "84ebb0bcb72b35104f09e341185311b99b2dc3ca76c33f0b369c3da7399e3008"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_elalto_otbs/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 421410
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_elalto_otbs/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 153968
      sha256: "7751d23ab71f9e2b36e285b0efb453ceb68247bd71ca77c477fab93cd519bd2d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_elalto_otbs/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_elalto_otbs/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_elalto_otbs/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.287664, -16.634047, -68.145463, -16.450684]
---

# OTBs El Alto

Capa vectorial lapaz:elalto_otbs de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `lapaz:elalto_otbs`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_elalto_otbs`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_elalto_otbs)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 598
- **Extensión WGS84:** `[-68.287664, -16.634047, -68.145463, -16.450684]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_elalto_otbs/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_elalto_otbs) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_elalto_otbs`).
[^metadata]: Metadatos de lapaz:elalto_otbs en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_elalto_otbs/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_elalto_otbs/datapackage.json`).
