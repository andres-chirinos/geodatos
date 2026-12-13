---
type: "Dataset"
title: "ArchivoPredio3D"
description: "Capa vectorial catastro:ArchivoPredio3D de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_archivopredio3d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_catastro_archivopredio3d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_archivopredio3d/metadata.json"
    title: "Metadatos de catastro:ArchivoPredio3D en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_archivopredio3d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "ArchivoPredio3D"
    alt_label:
      - "catastro:ArchivoPredio3D"
      - "geodatosbolivia_lapaz_sit_alt_catastro_archivopredio3d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_archivopredio3d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1188864
      sha256: "d1ffd4b0c947de63627bda2410c6531eda639ecfca073ce535a0fe61c9bda6b6"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_archivopredio3d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5167373
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_archivopredio3d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 439680
      sha256: "631c1329d839e24de2f4656f5ac58fe206a4cf3258955c72c297205b3b985cef"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_archivopredio3d/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_archivopredio3d/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_archivopredio3d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.165116, -16.5487, -68.074378, -16.482948]
---

# ArchivoPredio3D

Capa vectorial catastro:ArchivoPredio3D de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `catastro:ArchivoPredio3D`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_catastro_archivopredio3d`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_archivopredio3d)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 6940
- **Extensión WGS84:** `[-68.165116, -16.5487, -68.074378, -16.482948]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_archivopredio3d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_catastro_archivopredio3d) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_archivopredio3d`).
[^metadata]: Metadatos de catastro:ArchivoPredio3D en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_archivopredio3d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_archivopredio3d/datapackage.json`).
