---
type: "Dataset"
title: "Mapa de Riesgos 2011"
description: "Capa vectorial lapaz:riesgos2011b de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_riesgos2011b"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lapaz_riesgos2011b)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_riesgos2011b/metadata.json"
    title: "Metadatos de lapaz:riesgos2011b en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_riesgos2011b/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Riesgos 2011"
    alt_label:
      - "lapaz:riesgos2011b"
      - "geodatosbolivia_lapaz_sit_lapaz_riesgos2011b"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_riesgos2011b/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 680854
      sha256: "a8de75c9c55e0eb95551a0897b2be77dd23584151dd1740993fdeaaaad695d6b"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_riesgos2011b/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3043437
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_riesgos2011b/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 613146
      sha256: "072a86f429a3bb17fcc781feebc41b67a0798e31f031f3daea3994570c996f01"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_riesgos2011b/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_riesgos2011b/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_riesgos2011b/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.171015, -16.556651, -68.025271, -16.436584]
---

# Mapa de Riesgos 2011

Capa vectorial lapaz:riesgos2011b de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `lapaz:riesgos2011b`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_lapaz_riesgos2011b`](https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_riesgos2011b)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5000
- **Extensión WGS84:** `[-68.171015, -16.556651, -68.025271, -16.436584]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_riesgos2011b/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lapaz_riesgos2011b) (`https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_riesgos2011b`).
[^metadata]: Metadatos de lapaz:riesgos2011b en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_riesgos2011b/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_riesgos2011b/datapackage.json`).
