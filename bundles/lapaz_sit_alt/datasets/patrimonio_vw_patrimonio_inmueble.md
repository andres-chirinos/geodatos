---
type: "Dataset"
title: "vw_patrimonio_inmueble"
description: "Capa vectorial patrimonio:vw_patrimonio_inmueble de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_patrimonio_vw_patrimonio_inmueble"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_patrimonio_vw_patrimonio_inmueble)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_vw_patrimonio_inmueble/metadata.json"
    title: "Metadatos de patrimonio:vw_patrimonio_inmueble en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_vw_patrimonio_inmueble/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "vw_patrimonio_inmueble"
    alt_label:
      - "patrimonio:vw_patrimonio_inmueble"
      - "geodatosbolivia_lapaz_sit_alt_patrimonio_vw_patrimonio_inmueble"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_patrimonio_vw_patrimonio_inmueble/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 96194
      sha256: "3c1494aab27461746a8fa4c650d76d79589f23481a1970ab304d326b73fe5e53"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_patrimonio_vw_patrimonio_inmueble/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 485940
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_patrimonio_vw_patrimonio_inmueble/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 42265
      sha256: "7e84851b9a441f4ddaf6ea120927f26770eaac8bcf8e0e5a3c5b886b04c0477e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_vw_patrimonio_inmueble/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_vw_patrimonio_inmueble/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_vw_patrimonio_inmueble/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.16007, -16.539352, -68.070304, -16.468539]
---

# vw_patrimonio_inmueble

Capa vectorial patrimonio:vw_patrimonio_inmueble de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `patrimonio:vw_patrimonio_inmueble`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_patrimonio_vw_patrimonio_inmueble`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_patrimonio_vw_patrimonio_inmueble)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 264
- **Extensión WGS84:** `[-68.16007, -16.539352, -68.070304, -16.468539]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_vw_patrimonio_inmueble/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_patrimonio_vw_patrimonio_inmueble) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_patrimonio_vw_patrimonio_inmueble`).
[^metadata]: Metadatos de patrimonio:vw_patrimonio_inmueble en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_vw_patrimonio_inmueble/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_vw_patrimonio_inmueble/datapackage.json`).
