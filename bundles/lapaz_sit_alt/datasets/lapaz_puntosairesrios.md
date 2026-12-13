---
type: "Dataset"
title: "Ubicacion de Aires de Rio"
description: "Capa vectorial lapaz:PuntosAiresRios de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_puntosairesrios"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_puntosairesrios)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_puntosairesrios/metadata.json"
    title: "Metadatos de lapaz:PuntosAiresRios en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_puntosairesrios/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ubicacion de Aires de Rio"
    alt_label:
      - "lapaz:PuntosAiresRios"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_puntosairesrios"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_puntosairesrios/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6043
      sha256: "233ecfd63acc3932e2e2b3d4eca28a868eecac15d1854e11a306dcaf4fefaf7d"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_puntosairesrios/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 20891
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_puntosairesrios/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21228
      sha256: "8298461697cba052ade593de5d01acb86ca64580b172ef3836a2dfdc4946fbe3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_puntosairesrios/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_puntosairesrios/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_puntosairesrios/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.165331, -16.571669, -68.031314, -16.455261]
---

# Ubicacion de Aires de Rio

Capa vectorial lapaz:PuntosAiresRios de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `lapaz:PuntosAiresRios`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_puntosairesrios`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_puntosairesrios)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 92
- **Extensión WGS84:** `[-68.165331, -16.571669, -68.031314, -16.455261]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_puntosairesrios/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_puntosairesrios) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_puntosairesrios`).
[^metadata]: Metadatos de lapaz:PuntosAiresRios en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_puntosairesrios/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_puntosairesrios/datapackage.json`).
