---
type: "Dataset"
title: "Distritos Catastrales SC"
description: "Distritos Catastrales"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_distritoscatastrales_sc"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_catastro_distritoscatastrales_sc)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_distritoscatastrales_sc/metadata.json"
    title: "Metadatos de catastro:distritoscatastrales_SC en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_distritoscatastrales_sc/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Distritos Catastrales SC"
    alt_label:
      - "catastro:distritoscatastrales_SC"
      - "geodatosbolivia_lapaz_sit_alt_catastro_distritoscatastrales_sc"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_distritoscatastrales_sc/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 93424
      sha256: "67773bb82a754a476dfe4fade7b151690a878e3d41cc8deafaadc0d3b3759974"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_distritoscatastrales_sc/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 355321
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_distritoscatastrales_sc/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 54655
      sha256: "5faeaaa4eeb17cd7a8dd9442fd7c21361e8964f4afe2fcacd461a511099b4888"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_distritoscatastrales_sc/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_distritoscatastrales_sc/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_distritoscatastrales_sc/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.243076, -16.609218, -67.648913, -15.546832]
---

# Distritos Catastrales SC

Distritos Catastrales

## Ficha técnica

- **Capa original:** `catastro:distritoscatastrales_SC`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_catastro_distritoscatastrales_sc`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_distritoscatastrales_sc)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 42
- **Extensión WGS84:** `[-68.243076, -16.609218, -67.648913, -15.546832]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_distritoscatastrales_sc/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_catastro_distritoscatastrales_sc) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_distritoscatastrales_sc`).
[^metadata]: Metadatos de catastro:distritoscatastrales_SC en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_distritoscatastrales_sc/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_distritoscatastrales_sc/datapackage.json`).
