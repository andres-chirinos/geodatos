---
type: "Dataset"
title: "Catastro trazos"
description: "Catastro trazos fuera de linea"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_trazos_sc"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_catastro_trazos_sc)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_trazos_sc/metadata.json"
    title: "Metadatos de catastro:trazos_SC en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_trazos_sc/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Catastro trazos"
    alt_label:
      - "catastro:trazos_SC"
      - "geodatosbolivia_lapaz_sit_alt_catastro_trazos_sc"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_trazos_sc/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 21653803
      sha256: "36c6062b27e6b7e4fd10ac0dedd01d1348e59e5022e1be8565568c74d3fc3e10"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_trazos_sc/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 90853772
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_trazos_sc/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1485122
      sha256: "d3ca7b729cbabce9f29e6503a468ef4b70c755ef8052e23f6e451afedc9be165"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_trazos_sc/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_trazos_sc/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_trazos_sc/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.171008, -16.600878, -68.010326, -16.436964]
---

# Catastro trazos

Catastro trazos fuera de linea

## Ficha técnica

- **Capa original:** `catastro:trazos_SC`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_catastro_trazos_sc`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_trazos_sc)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 12443
- **Extensión WGS84:** `[-68.171008, -16.600878, -68.010326, -16.436964]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_trazos_sc/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_catastro_trazos_sc) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_trazos_sc`).
[^metadata]: Metadatos de catastro:trazos_SC en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_trazos_sc/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_trazos_sc/datapackage.json`).
