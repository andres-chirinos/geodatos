---
type: "Dataset"
title: "Estructura vial ciudad de El Alto"
description: "Capa vectorial lapaz:elalto_vias de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_elalto_vias"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_elalto_vias)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_elalto_vias/metadata.json"
    title: "Metadatos de lapaz:elalto_vias en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_elalto_vias/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Estructura vial ciudad de El Alto"
    alt_label:
      - "lapaz:elalto_vias"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_elalto_vias"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_elalto_vias/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1194315
      sha256: "b3697684bdf0bc1be99916f881c028b471b2ac80234b2f22596a1662c36c9063"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_elalto_vias/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6813917
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_elalto_vias/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 696596
      sha256: "5feb750f88401aac63a39e32b5737171ee3a4ef1105b586f8bc6ddf7da9688f2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_elalto_vias/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_elalto_vias/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_elalto_vias/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.290161, -16.656432, -68.145222, -16.449077]
---

# Estructura vial ciudad de El Alto

Capa vectorial lapaz:elalto_vias de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `lapaz:elalto_vias`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_elalto_vias`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_elalto_vias)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 22837
- **Extensión WGS84:** `[-68.290161, -16.656432, -68.145222, -16.449077]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_elalto_vias/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_elalto_vias) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_elalto_vias`).
[^metadata]: Metadatos de lapaz:elalto_vias en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_elalto_vias/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_elalto_vias/datapackage.json`).
