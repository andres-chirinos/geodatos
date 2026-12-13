---
type: "Dataset"
title: "vwCatastroGesProTramiteCatastro"
description: "Capa vectorial levantamiento:vwCatastroGesProTramiteCatastro de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_levantamiento_vwcatastrogesprotramitecatastro"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_levantamiento_vwcatastrogesprotramitecatastro)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/levantamiento_vwcatastrogesprotramitecatastro/metadata.json"
    title: "Metadatos de levantamiento:vwCatastroGesProTramiteCatastro en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/levantamiento_vwcatastrogesprotramitecatastro/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "vwCatastroGesProTramiteCatastro"
    alt_label:
      - "levantamiento:vwCatastroGesProTramiteCatastro"
      - "geodatosbolivia_lapaz_sit_alt_levantamiento_vwcatastrogesprotramitecatastro"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_levantamiento_vwcatastrogesprotramitecatastro/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3019881
      sha256: "69d6131560b13a391c367983a1390d44c0e04694a7062c428028eddee27a592f"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_levantamiento_vwcatastrogesprotramitecatastro/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 33126134
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_levantamiento_vwcatastrogesprotramitecatastro/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 631416
      sha256: "a84e1376dfbaf9c06349d86720a2791dcfa0e6fac246b0a7d594a3d4acd59ff1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/levantamiento_vwcatastrogesprotramitecatastro/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/levantamiento_vwcatastrogesprotramitecatastro/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/levantamiento_vwcatastrogesprotramitecatastro/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170855, -16.600288, -68.011836, -16.429044]
---

# vwCatastroGesProTramiteCatastro

Capa vectorial levantamiento:vwCatastroGesProTramiteCatastro de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `levantamiento:vwCatastroGesProTramiteCatastro`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_levantamiento_vwcatastrogesprotramitecatastro`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_levantamiento_vwcatastrogesprotramitecatastro)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 35423
- **Extensión WGS84:** `[-68.170855, -16.600288, -68.011836, -16.429044]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/levantamiento_vwcatastrogesprotramitecatastro/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_levantamiento_vwcatastrogesprotramitecatastro) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_levantamiento_vwcatastrogesprotramitecatastro`).
[^metadata]: Metadatos de levantamiento:vwCatastroGesProTramiteCatastro en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/levantamiento_vwcatastrogesprotramitecatastro/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/levantamiento_vwcatastrogesprotramitecatastro/datapackage.json`).
