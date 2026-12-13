---
type: "Dataset"
title: "Lineas Alta Tension DE LA PAZ"
description: "Capa vectorial sit:delapaz_lineasaltatension de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_delapaz_lineasaltatension"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_delapaz_lineasaltatension)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_delapaz_lineasaltatension/metadata.json"
    title: "Metadatos de sit:delapaz_lineasaltatension en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_delapaz_lineasaltatension/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Lineas Alta Tension DE LA PAZ"
    alt_label:
      - "sit:delapaz_lineasaltatension"
      - "geodatosbolivia_lapaz_sit_alt_sit_delapaz_lineasaltatension"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_delapaz_lineasaltatension/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 22036
      sha256: "b974ae740b4c6a8f1998440c02dd34dae0eb43327176a72a04e2c6ddee60857d"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_delapaz_lineasaltatension/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 69189
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_delapaz_lineasaltatension/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 28089
      sha256: "b4b490e07b0fa8442928b81db0bf47cd09601a7f169a936e3b68cb433e3a06be"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_delapaz_lineasaltatension/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_delapaz_lineasaltatension/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_delapaz_lineasaltatension/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.034611, -16.650663, -68.063118, -15.764972]
---

# Lineas Alta Tension DE LA PAZ

Capa vectorial sit:delapaz_lineasaltatension de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:delapaz_lineasaltatension`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_delapaz_lineasaltatension`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_delapaz_lineasaltatension)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 40
- **Extensión WGS84:** `[-69.034611, -16.650663, -68.063118, -15.764972]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_delapaz_lineasaltatension/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_delapaz_lineasaltatension) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_delapaz_lineasaltatension`).
[^metadata]: Metadatos de sit:delapaz_lineasaltatension en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_delapaz_lineasaltatension/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_delapaz_lineasaltatension/datapackage.json`).
