---
type: "Dataset"
title: "Patrimonio Espacios Públicos de Carácter Patrimonila"
description: "Mapa 05 - Espacios Públicos de Carácter Patrimonial, DM 17/2025."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_patrimonio_espaciospublicosccp"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_patrimonio_espaciospublicosccp)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_espaciospublicosccp/metadata.json"
    title: "Metadatos de patrimonio:espaciosPublicosCCP en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_espaciospublicosccp/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Patrimonio Espacios Públicos de Carácter Patrimonila"
    alt_label:
      - "patrimonio:espaciosPublicosCCP"
      - "geodatosbolivia_lapaz_sit_alt_patrimonio_espaciospublicosccp"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_patrimonio_espaciospublicosccp/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 28002
      sha256: "043c0ada401062ec93e2bb05fb76e166e5a976bbf15df8ebecf8b754ae120d4f"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_patrimonio_espaciospublicosccp/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 94067
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_patrimonio_espaciospublicosccp/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24470
      sha256: "b8d021a8fc60fac3038bca5a6c241353dc247345017c540c12b77760ed97a716"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_espaciospublicosccp/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_espaciospublicosccp/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_espaciospublicosccp/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.139996, -16.542254, -68.077552, -16.483251]
---

# Patrimonio Espacios Públicos de Carácter Patrimonila

Mapa 05 - Espacios Públicos de Carácter Patrimonial, DM 17/2025.

## Ficha técnica

- **Capa original:** `patrimonio:espaciosPublicosCCP`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_patrimonio_espaciospublicosccp`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_patrimonio_espaciospublicosccp)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 35
- **Extensión WGS84:** `[-68.139996, -16.542254, -68.077552, -16.483251]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_espaciospublicosccp/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_patrimonio_espaciospublicosccp) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_patrimonio_espaciospublicosccp`).
[^metadata]: Metadatos de patrimonio:espaciosPublicosCCP en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_espaciospublicosccp/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_espaciospublicosccp/datapackage.json`).
