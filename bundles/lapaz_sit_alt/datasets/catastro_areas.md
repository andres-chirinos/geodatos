---
type: "Dataset"
title: "catastroareas"
description: "Capa vectorial catastro:areas de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit_alt"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_areas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_catastro_areas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_areas/metadata.json"
    title: "Metadatos de catastro:areas en geodatos"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "catastroareas"
    alt_label:
      - "catastro:areas"
      - "geodatosbolivia_lapaz_sit_alt_catastro_areas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_areas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 18616280
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_areas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 55048573
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit_alt.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  coverage:
    spatial_bbox: [-68.171151, -16.603697, -68.024989, -16.43499]
---

# catastroareas

Capa vectorial catastro:areas de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `catastro:areas`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_catastro_areas`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_areas)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 40834
- **Extensión WGS84:** `[-68.171151, -16.603697, -68.024989, -16.43499]`

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_catastro_areas) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_areas`).
[^metadata]: Metadatos de catastro:areas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_areas/metadata.json`).
