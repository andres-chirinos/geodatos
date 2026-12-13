---
type: "Dataset"
title: "Programa Operativo Anual"
description: "Capa vectorial sim:poa de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sim_poa"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sim_poa)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sim_poa/metadata.json"
    title: "Metadatos de sim:poa en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sim_poa/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Programa Operativo Anual"
    alt_label:
      - "sim:poa"
      - "geodatosbolivia_lapaz_sit_alt_sim_poa"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sim_poa/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 130539
      sha256: "6226417f4791f5b7bd097753910ba61247bd99bf1b640dc4d355805e27262f19"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sim_poa/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1182807
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sim_poa/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 90977
      sha256: "8df93b72670ef2973d591ea37772ae7257a051d603a19d95dd094bcf582e617c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sim_poa/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sim_poa/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sim_poa/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.249741, -16.600529, -67.62393, -15.664088]
---

# Programa Operativo Anual

Capa vectorial sim:poa de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sim:poa`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sim_poa`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sim_poa)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1437
- **Extensión WGS84:** `[-68.249741, -16.600529, -67.62393, -15.664088]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sim_poa/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sim_poa) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sim_poa`).
[^metadata]: Metadatos de sim:poa en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sim_poa/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sim_poa/datapackage.json`).
