---
type: "Dataset"
title: "Predios con Preservación Morfológica"
description: "Predios con Preservación Morfológica, DM 17 2025"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_patrimonio_preservmorfologica"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_patrimonio_preservmorfologica)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_preservmorfologica/metadata.json"
    title: "Metadatos de patrimonio:preservMorfologica en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_preservmorfologica/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Predios con Preservación Morfológica"
    alt_label:
      - "patrimonio:preservMorfologica"
      - "geodatosbolivia_lapaz_sit_alt_patrimonio_preservmorfologica"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_patrimonio_preservmorfologica/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 42128
      sha256: "b2a09e00aeae3d7aac45afcbc7537931796318aad66d9c0f0d74f34c5760bd81"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_patrimonio_preservmorfologica/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 187559
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_patrimonio_preservmorfologica/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 36303
      sha256: "1932822d2e8c776d6e0e4532d75591949fb64b38230127e08d57670967fec3a4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_preservmorfologica/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_preservmorfologica/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_preservmorfologica/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.142796, -16.529275, -68.10736, -16.487214]
---

# Predios con Preservación Morfológica

Predios con Preservación Morfológica, DM 17 2025

## Ficha técnica

- **Capa original:** `patrimonio:preservMorfologica`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_patrimonio_preservmorfologica`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_patrimonio_preservmorfologica)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 302
- **Extensión WGS84:** `[-68.142796, -16.529275, -68.10736, -16.487214]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_preservmorfologica/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_patrimonio_preservmorfologica) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_patrimonio_preservmorfologica`).
[^metadata]: Metadatos de patrimonio:preservMorfologica en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_preservmorfologica/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_preservmorfologica/datapackage.json`).
