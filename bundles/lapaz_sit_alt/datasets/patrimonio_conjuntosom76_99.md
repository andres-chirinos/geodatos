---
type: "Dataset"
title: "Conjuntos Urb. calles y plazas OM 76 99"
description: "Conjuntos, recorridos OM 76 99, DM 17 2025"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_patrimonio_conjuntosom76_99"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_patrimonio_conjuntosom76_99)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_conjuntosom76_99/metadata.json"
    title: "Metadatos de patrimonio:conjuntosOM76_99 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_conjuntosom76_99/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Conjuntos Urb. calles y plazas OM 76 99"
    alt_label:
      - "patrimonio:conjuntosOM76_99"
      - "geodatosbolivia_lapaz_sit_alt_patrimonio_conjuntosom76_99"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_patrimonio_conjuntosom76_99/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 13122
      sha256: "600a4dc96a6f4662fcf7158411d1a468dcbc3b386710870fda63682166960721"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_patrimonio_conjuntosom76_99/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 31358
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_patrimonio_conjuntosom76_99/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19727
      sha256: "59929c6dcf301a48b63e1c6b357f9a239d832f5a371de453d5d241a318e4aeff"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_conjuntosom76_99/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_conjuntosom76_99/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_conjuntosom76_99/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.138691, -16.528208, -68.108098, -16.491283]
---

# Conjuntos Urb. calles y plazas OM 76 99

Conjuntos, recorridos OM 76 99, DM 17 2025

## Ficha técnica

- **Capa original:** `patrimonio:conjuntosOM76_99`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_patrimonio_conjuntosom76_99`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_patrimonio_conjuntosom76_99)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 11
- **Extensión WGS84:** `[-68.138691, -16.528208, -68.108098, -16.491283]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_conjuntosom76_99/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_patrimonio_conjuntosom76_99) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_patrimonio_conjuntosom76_99`).
[^metadata]: Metadatos de patrimonio:conjuntosOM76_99 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_conjuntosom76_99/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_conjuntosom76_99/datapackage.json`).
