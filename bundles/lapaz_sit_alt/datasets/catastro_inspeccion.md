---
type: "Dataset"
title: "Lotes inspeccion"
description: "Capa vectorial catastro:inspeccion de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_inspeccion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_catastro_inspeccion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_inspeccion/metadata.json"
    title: "Metadatos de catastro:inspeccion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_inspeccion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Lotes inspeccion"
    alt_label:
      - "catastro:inspeccion"
      - "geodatosbolivia_lapaz_sit_alt_catastro_inspeccion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_inspeccion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3353087
      sha256: "6f3645e54250c551555d9ef57fcbe729710e67779c0e130be94c59b3ee0f99f4"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_inspeccion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 21248410
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_inspeccion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1063313
      sha256: "0cff7407d5627eeae8bc16fd4fa00a9a1de80fe67281f7585042dc3f0b4dbb76"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_inspeccion/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_inspeccion/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_inspeccion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170904, -16.592405, -68.024499, -16.434606]
---

# Lotes inspeccion

Capa vectorial catastro:inspeccion de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `catastro:inspeccion`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_catastro_inspeccion`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_inspeccion)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 20613
- **Extensión WGS84:** `[-68.170904, -16.592405, -68.024499, -16.434606]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_inspeccion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_catastro_inspeccion) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_inspeccion`).
[^metadata]: Metadatos de catastro:inspeccion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_inspeccion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_inspeccion/datapackage.json`).
