---
type: "Dataset"
title: "Puntos de Control Catastro"
description: "Capa vectorial lev:puntocontrolCatastro de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lev_puntocontrolcatastro"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lev_puntocontrolcatastro)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_puntocontrolcatastro/metadata.json"
    title: "Metadatos de lev:puntocontrolCatastro en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_puntocontrolcatastro/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Puntos de Control Catastro"
    alt_label:
      - "lev:puntocontrolCatastro"
      - "geodatosbolivia_lapaz_sit_alt_lev_puntocontrolcatastro"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lev_puntocontrolcatastro/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 149015
      sha256: "e387e8465d7c0885bfc9247d58ca1e876e3d8f5f8ed96a547e5b3b392dcf3e3c"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lev_puntocontrolcatastro/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1269000
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lev_puntocontrolcatastro/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 91035
      sha256: "b7d71d289a6c64d59b97586995c1da5e65a7b58ae93688bbbf18d33c36c9049f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_puntocontrolcatastro/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_puntocontrolcatastro/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_puntocontrolcatastro/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170221, -16.590957, -68.023884, -16.398069]
---

# Puntos de Control Catastro

Capa vectorial lev:puntocontrolCatastro de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `lev:puntocontrolCatastro`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lev_puntocontrolcatastro`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lev_puntocontrolcatastro)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 2010
- **Extensión WGS84:** `[-68.170221, -16.590957, -68.023884, -16.398069]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_puntocontrolcatastro/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lev_puntocontrolcatastro) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lev_puntocontrolcatastro`).
[^metadata]: Metadatos de lev:puntocontrolCatastro en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_puntocontrolcatastro/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_puntocontrolcatastro/datapackage.json`).
