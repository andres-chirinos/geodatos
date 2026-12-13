---
type: "Dataset"
title: "Inmuebles patrimoniales"
description: "Inmuebles patrimoniales históricos, arquitectónicos y urbanos. Recopilados desde 2007 a 2012, por la OMC-UPMN, OMPD-DATC, en el marco de la O.D. No. 529/2012."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_inmuebles_phau"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_inmuebles_phau)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_inmuebles_phau/metadata.json"
    title: "Metadatos de lapaz:inmuebles_phau en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_inmuebles_phau/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Inmuebles patrimoniales"
    alt_label:
      - "lapaz:inmuebles_phau"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_inmuebles_phau"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_inmuebles_phau/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 146641
      sha256: "f9942fefd2513afb27c724d5c2189e0f99e7f76a2b2c357af17542f5ae2f163b"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_inmuebles_phau/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 724323
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_inmuebles_phau/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 74782
      sha256: "379169200e72c027f9f1cf42af4d38387ade5e567f767254fcecfd986cff6438"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_inmuebles_phau/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_inmuebles_phau/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_inmuebles_phau/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.145703, -16.541081, -68.086082, -16.488289]
---

# Inmuebles patrimoniales

Inmuebles patrimoniales históricos, arquitectónicos y urbanos. Recopilados desde 2007 a 2012, por la OMC-UPMN, OMPD-DATC, en el marco de la O.D. No. 529/2012.

## Ficha técnica

- **Capa original:** `lapaz:inmuebles_phau`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_inmuebles_phau`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_inmuebles_phau)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1101
- **Extensión WGS84:** `[-68.145703, -16.541081, -68.086082, -16.488289]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_inmuebles_phau/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_inmuebles_phau) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_inmuebles_phau`).
[^metadata]: Metadatos de lapaz:inmuebles_phau en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_inmuebles_phau/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_inmuebles_phau/datapackage.json`).
