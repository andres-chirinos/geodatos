---
type: "Dataset"
title: "Reporte de Casos Red 114"
description: "Capa vectorial sit:reporteCasosRed114 de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_reportecasosred114"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_reportecasosred114)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_reportecasosred114/metadata.json"
    title: "Metadatos de sit:reporteCasosRed114 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_reportecasosred114/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Reporte de Casos Red 114"
    alt_label:
      - "sit:reporteCasosRed114"
      - "geodatosbolivia_lapaz_sit_alt_sit_reportecasosred114"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_reportecasosred114/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 356382
      sha256: "d09c2b812655ce28b7b1f4a6279065f379293da46936453fff91003c257211ce"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_reportecasosred114/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3135752
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_reportecasosred114/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 70985
      sha256: "2b877cc5cba525a7cfa625f7b9e85fd9b33155bd9022f9782cb7edb2ce209944"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_reportecasosred114/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_reportecasosred114/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_reportecasosred114/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.168425, -16.601401, -67.653382, -15.77575]
---

# Reporte de Casos Red 114

Capa vectorial sit:reporteCasosRed114 de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:reporteCasosRed114`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_reportecasosred114`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_reportecasosred114)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 2890
- **Extensión WGS84:** `[-68.168425, -16.601401, -67.653382, -15.77575]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_reportecasosred114/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_reportecasosred114) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_reportecasosred114`).
[^metadata]: Metadatos de sit:reporteCasosRed114 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_reportecasosred114/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_reportecasosred114/datapackage.json`).
