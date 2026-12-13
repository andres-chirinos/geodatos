---
type: "Dataset"
title: "Planimetrias No validadas (poligonos)"
description: "Capa vectorial sit:nv_poligonos de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_nv_poligonos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_nv_poligonos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_nv_poligonos/metadata.json"
    title: "Metadatos de sit:nv_poligonos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_nv_poligonos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Planimetrias No validadas (poligonos)"
    alt_label:
      - "sit:nv_poligonos"
      - "geodatosbolivia_lapaz_sit_alt_sit_nv_poligonos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_nv_poligonos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2473419
      sha256: "96f31adf833821de101034b4c71a32de456d05eaa30d633e3974c6b27973192a"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_nv_poligonos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8112620
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_nv_poligonos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 177704
      sha256: "67c0f6a6e419fdb1e572f3d347c6fb767569589576834a5c6ceef7a58c0e3903"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_nv_poligonos/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_nv_poligonos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_nv_poligonos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.14827, -16.586404, -68.020821, -16.430427]
---

# Planimetrias No validadas (poligonos)

Capa vectorial sit:nv_poligonos de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:nv_poligonos`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_nv_poligonos`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_nv_poligonos)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 850
- **Extensión WGS84:** `[-68.14827, -16.586404, -68.020821, -16.430427]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_nv_poligonos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_nv_poligonos) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_nv_poligonos`).
[^metadata]: Metadatos de sit:nv_poligonos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_nv_poligonos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_nv_poligonos/datapackage.json`).
