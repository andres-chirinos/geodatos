---
type: "Dataset"
title: "riesgo_vulnerabilidad"
description: "Capa vectorial lapaz:riesgo_vulnerabilidad de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_riesgo_vulnerabilidad"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_riesgo_vulnerabilidad)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_riesgo_vulnerabilidad/metadata.json"
    title: "Metadatos de lapaz:riesgo_vulnerabilidad en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_riesgo_vulnerabilidad/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "riesgo_vulnerabilidad"
    alt_label:
      - "lapaz:riesgo_vulnerabilidad"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_riesgo_vulnerabilidad"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_riesgo_vulnerabilidad/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 414355
      sha256: "68293177307816c0b3181ff5a3cfb39336ceb2ecf1e2a9cdf0ade2cb58d22f9b"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_riesgo_vulnerabilidad/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1190032
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_riesgo_vulnerabilidad/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 191240
      sha256: "1be4b64305933a5ae991dd70a49d3d6bde275cc1b45fb2e6b51fedcc0c825684"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_riesgo_vulnerabilidad/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_riesgo_vulnerabilidad/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_riesgo_vulnerabilidad/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.171438, -16.602078, -68.016913, -16.436333]
---

# riesgo_vulnerabilidad

Capa vectorial lapaz:riesgo_vulnerabilidad de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `lapaz:riesgo_vulnerabilidad`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_riesgo_vulnerabilidad`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_riesgo_vulnerabilidad)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 481
- **Extensión WGS84:** `[-68.171438, -16.602078, -68.016913, -16.436333]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_riesgo_vulnerabilidad/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_riesgo_vulnerabilidad) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_riesgo_vulnerabilidad`).
[^metadata]: Metadatos de lapaz:riesgo_vulnerabilidad en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_riesgo_vulnerabilidad/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_riesgo_vulnerabilidad/datapackage.json`).
