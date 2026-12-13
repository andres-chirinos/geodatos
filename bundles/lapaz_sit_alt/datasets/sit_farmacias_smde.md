---
type: "Dataset"
title: "Farmacias SMDE"
description: "Base de Farmacias de la Secretaría Municipal de Desarrollo Económico"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_farmacias_smde"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_farmacias_smde)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_farmacias_smde/metadata.json"
    title: "Metadatos de sit:farmacias_smde en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_farmacias_smde/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Farmacias SMDE"
    alt_label:
      - "sit:farmacias_smde"
      - "geodatosbolivia_lapaz_sit_alt_sit_farmacias_smde"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_farmacias_smde/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 38765
      sha256: "fa0f84b855ab27c66ebd8d14460b66fdc30935f486548e5c6356b5913dd0b1aa"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_farmacias_smde/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 299100
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_farmacias_smde/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 38306
      sha256: "3e0ed5593da33e83abe4e2085099d157a5a794106bd70e92d00c922892acefc4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_farmacias_smde/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_farmacias_smde/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_farmacias_smde/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.167386, -16.567393, -68.04324, -16.449984]
---

# Farmacias SMDE

Base de Farmacias de la Secretaría Municipal de Desarrollo Económico

## Ficha técnica

- **Capa original:** `sit:farmacias_smde`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_farmacias_smde`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_farmacias_smde)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 594
- **Extensión WGS84:** `[-68.167386, -16.567393, -68.04324, -16.449984]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_farmacias_smde/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_farmacias_smde) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_farmacias_smde`).
[^metadata]: Metadatos de sit:farmacias_smde en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_farmacias_smde/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_farmacias_smde/datapackage.json`).
