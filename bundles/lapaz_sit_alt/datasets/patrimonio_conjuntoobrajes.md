---
type: "Dataset"
title: "Conjunto Obrajes"
description: "Capa vectorial patrimonio:conjuntoObrajes de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_patrimonio_conjuntoobrajes"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_patrimonio_conjuntoobrajes)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_conjuntoobrajes/metadata.json"
    title: "Metadatos de patrimonio:conjuntoObrajes en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_conjuntoobrajes/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Conjunto Obrajes"
    alt_label:
      - "patrimonio:conjuntoObrajes"
      - "geodatosbolivia_lapaz_sit_alt_patrimonio_conjuntoobrajes"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_patrimonio_conjuntoobrajes/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11391
      sha256: "28332c63dddef9d362028f1a84d074c5826bc0db64a800cee01ee463a1e11cf2"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_patrimonio_conjuntoobrajes/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 24441
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_patrimonio_conjuntoobrajes/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18927
      sha256: "13665b2355a54de927347a242b7b083a824f60bea58a0489c660e82fa10e27b7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_conjuntoobrajes/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_conjuntoobrajes/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_conjuntoobrajes/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.115329, -16.53119, -68.099741, -16.519042]
---

# Conjunto Obrajes

Capa vectorial patrimonio:conjuntoObrajes de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `patrimonio:conjuntoObrajes`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_patrimonio_conjuntoobrajes`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_patrimonio_conjuntoobrajes)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-68.115329, -16.53119, -68.099741, -16.519042]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_conjuntoobrajes/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_patrimonio_conjuntoobrajes) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_patrimonio_conjuntoobrajes`).
[^metadata]: Metadatos de patrimonio:conjuntoObrajes en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_conjuntoobrajes/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_conjuntoobrajes/datapackage.json`).
