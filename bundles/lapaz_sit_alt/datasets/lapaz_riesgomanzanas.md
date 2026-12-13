---
type: "Dataset"
title: "Manzanas Riesgo"
description: "Capa vectorial lapaz:RiesgoManzanas de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_riesgomanzanas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_riesgomanzanas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_riesgomanzanas/metadata.json"
    title: "Metadatos de lapaz:RiesgoManzanas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_riesgomanzanas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Manzanas Riesgo"
    alt_label:
      - "lapaz:RiesgoManzanas"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_riesgomanzanas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_riesgomanzanas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9972
      sha256: "8a9929c651fe6664216ae7a0ce67e8fb4715879d535746ae74eb8d4dbc3a2064"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_riesgomanzanas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 48947
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_riesgomanzanas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24148
      sha256: "95f5c285732e4186ff9e759d8aab3173ff0ff5b8b8bb3e6bd82eaa817215c746"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_riesgomanzanas/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_riesgomanzanas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_riesgomanzanas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.101557, -16.507265, -68.084705, -16.495826]
---

# Manzanas Riesgo

Capa vectorial lapaz:RiesgoManzanas de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `lapaz:RiesgoManzanas`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_riesgomanzanas`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_riesgomanzanas)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 194
- **Extensión WGS84:** `[-68.101557, -16.507265, -68.084705, -16.495826]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_riesgomanzanas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_riesgomanzanas) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_riesgomanzanas`).
[^metadata]: Metadatos de lapaz:RiesgoManzanas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_riesgomanzanas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_riesgomanzanas/datapackage.json`).
