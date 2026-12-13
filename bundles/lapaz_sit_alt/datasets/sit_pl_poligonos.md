---
type: "Dataset"
title: "Planimetria Polígonos"
description: "Capa vectorial sit:pl_poligonos de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_pl_poligonos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_pl_poligonos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_pl_poligonos/metadata.json"
    title: "Metadatos de sit:pl_poligonos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_pl_poligonos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Planimetria Polígonos"
    alt_label:
      - "sit:pl_poligonos"
      - "geodatosbolivia_lapaz_sit_alt_sit_pl_poligonos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_pl_poligonos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 36795887
      sha256: "c5086c8fac6d677c3107ccdd2ed0047e5b3eb78adadd3a756768a7f9c2305818"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_pl_poligonos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 196230440
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_pl_poligonos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 5427464
      sha256: "9238c36c1fd138aa1225c37b9fde55417bdf6ca8e56ed313aadbaef6b0a7960d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_pl_poligonos/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_pl_poligonos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_pl_poligonos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170923, -16.645158, -68.022728, -16.436267]
---

# Planimetria Polígonos

Capa vectorial sit:pl_poligonos de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:pl_poligonos`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_pl_poligonos`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_pl_poligonos)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 91831
- **Extensión WGS84:** `[-68.170923, -16.645158, -68.022728, -16.436267]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_pl_poligonos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_pl_poligonos) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_pl_poligonos`).
[^metadata]: Metadatos de sit:pl_poligonos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_pl_poligonos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_pl_poligonos/datapackage.json`).
