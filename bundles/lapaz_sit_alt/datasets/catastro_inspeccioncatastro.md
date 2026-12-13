---
type: "Dataset"
title: "Catastro Punto Inspeccion"
description: "Capa vectorial catastro:inspeccionCatastro de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_inspeccioncatastro"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_catastro_inspeccioncatastro)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_inspeccioncatastro/metadata.json"
    title: "Metadatos de catastro:inspeccionCatastro en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_inspeccioncatastro/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Catastro Punto Inspeccion"
    alt_label:
      - "catastro:inspeccionCatastro"
      - "geodatosbolivia_lapaz_sit_alt_catastro_inspeccioncatastro"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_inspeccioncatastro/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3353598
      sha256: "c9d52ebaad641b8dd42a70e399f9a9cd4494c3ac17b1b7965e926947af84b10a"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_inspeccioncatastro/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 22214322
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_inspeccioncatastro/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1129263
      sha256: "38199690400c004146a7ae5702106fae53f8afa93488430b7bc91b121d1bc9ab"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_inspeccioncatastro/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_inspeccioncatastro/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_inspeccioncatastro/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170904, -16.592405, -68.024499, -16.434606]
---

# Catastro Punto Inspeccion

Capa vectorial catastro:inspeccionCatastro de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `catastro:inspeccionCatastro`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_catastro_inspeccioncatastro`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_inspeccioncatastro)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 20490
- **Extensión WGS84:** `[-68.170904, -16.592405, -68.024499, -16.434606]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_inspeccioncatastro/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_catastro_inspeccioncatastro) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_inspeccioncatastro`).
[^metadata]: Metadatos de catastro:inspeccionCatastro en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_inspeccioncatastro/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_inspeccioncatastro/datapackage.json`).
