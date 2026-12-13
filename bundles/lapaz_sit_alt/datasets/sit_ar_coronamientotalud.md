---
type: "Dataset"
title: "Aire de rio coronamiento de talud"
description: "Capa vectorial sit:ar_coronamientotalud de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_ar_coronamientotalud"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_ar_coronamientotalud)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ar_coronamientotalud/metadata.json"
    title: "Metadatos de sit:ar_coronamientotalud en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ar_coronamientotalud/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Aire de rio coronamiento de talud"
    alt_label:
      - "sit:ar_coronamientotalud"
      - "geodatosbolivia_lapaz_sit_alt_sit_ar_coronamientotalud"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_ar_coronamientotalud/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4636030
      sha256: "f53c84bc585d59fa2f810cd0af7193ce4b21e80ad8b6fe44c17eb0f836cb4454"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_ar_coronamientotalud/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 13030966
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_ar_coronamientotalud/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 723156
      sha256: "b5521a77401ca17dd0c6ca2b280a6a576f03a833c8c159a205ee3d6d63b57476"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ar_coronamientotalud/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ar_coronamientotalud/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ar_coronamientotalud/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.16777, -16.61535, -68.006101, -16.403372]
---

# Aire de rio coronamiento de talud

Capa vectorial sit:ar_coronamientotalud de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:ar_coronamientotalud`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_ar_coronamientotalud`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_ar_coronamientotalud)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1852
- **Extensión WGS84:** `[-68.16777, -16.61535, -68.006101, -16.403372]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ar_coronamientotalud/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_ar_coronamientotalud) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_ar_coronamientotalud`).
[^metadata]: Metadatos de sit:ar_coronamientotalud en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ar_coronamientotalud/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ar_coronamientotalud/datapackage.json`).
