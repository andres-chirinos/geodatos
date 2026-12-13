---
type: "Dataset"
title: "Ubicacion FPD"
description: "Capa vectorial lapaz:ubicacion_fpd de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_ubicacion_fpd"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_ubicacion_fpd)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_ubicacion_fpd/metadata.json"
    title: "Metadatos de lapaz:ubicacion_fpd en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_ubicacion_fpd/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ubicacion FPD"
    alt_label:
      - "lapaz:ubicacion_fpd"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_ubicacion_fpd"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_ubicacion_fpd/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1507360
      sha256: "054cd5f189df9680f2a0f837174a0d540f3f507bded661f0db5bd93503f5c7fb"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_ubicacion_fpd/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 13331124
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_ubicacion_fpd/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 403072
      sha256: "237ff294046c4dfb1a1658e85652027048c6425b955cf19f8c66311ef97530ab"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_ubicacion_fpd/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_ubicacion_fpd/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_ubicacion_fpd/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170795, -16.599906, -68.029942, -16.442316]
---

# Ubicacion FPD

Capa vectorial lapaz:ubicacion_fpd de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `lapaz:ubicacion_fpd`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_ubicacion_fpd`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_ubicacion_fpd)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 18258
- **Extensión WGS84:** `[-68.170795, -16.599906, -68.029942, -16.442316]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_ubicacion_fpd/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_ubicacion_fpd) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_ubicacion_fpd`).
[^metadata]: Metadatos de lapaz:ubicacion_fpd en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_ubicacion_fpd/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_ubicacion_fpd/datapackage.json`).
