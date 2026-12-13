---
type: "Dataset"
title: "Restitucion 2006"
description: "Capa vectorial lapaz:rest2006_Merge de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_rest2006_merge"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_rest2006_merge)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_rest2006_merge/metadata.json"
    title: "Metadatos de lapaz:rest2006_Merge en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_rest2006_merge/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Restitucion 2006"
    alt_label:
      - "lapaz:rest2006_Merge"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_rest2006_merge"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_rest2006_merge/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8159941
      sha256: "60049fb88ecacbbdab062cc9903cd8fec6f195d5103ed1e6d61cdd63ee0baf0c"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_rest2006_merge/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 41287057
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_rest2006_merge/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1644469
      sha256: "01319b9809d60f780c562fedfaa81c1056f772277735dc838f1def826a1f5bfe"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_rest2006_merge/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_rest2006_merge/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_rest2006_merge/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170928, -16.518612, -68.125899, -16.48375]
---

# Restitucion 2006

Capa vectorial lapaz:rest2006_Merge de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `lapaz:rest2006_Merge`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_rest2006_merge`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_rest2006_merge)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 100000
- **Extensión WGS84:** `[-68.170928, -16.518612, -68.125899, -16.48375]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_rest2006_merge/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_rest2006_merge) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_rest2006_merge`).
[^metadata]: Metadatos de lapaz:rest2006_Merge en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_rest2006_merge/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_rest2006_merge/datapackage.json`).
