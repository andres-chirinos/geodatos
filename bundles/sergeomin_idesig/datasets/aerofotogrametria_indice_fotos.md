---
type: "Dataset"
title: "INDICE_FOTOS"
description: "Capa vectorial aerofotogrametria:INDICE_FOTOS de Catálogo IDESIG de Sergeomin archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "sergeomin_idesig"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_sergeomin_idesig_aerofotogrametria_indice_fotos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_sergeomin_idesig_aerofotogrametria_indice_fotos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/aerofotogrametria_indice_fotos/metadata.json"
    title: "Metadatos de aerofotogrametria:INDICE_FOTOS en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/aerofotogrametria_indice_fotos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "INDICE_FOTOS"
    alt_label:
      - "aerofotogrametria:INDICE_FOTOS"
      - "geodatosbolivia_sergeomin_idesig_aerofotogrametria_indice_fotos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_sergeomin_idesig_aerofotogrametria_indice_fotos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1244525
      sha256: "e68bcbf231087c59aaa891fa53f901ca622bc819ae9bd30c78b98f948ed19965"
    - ref: "https://archive.org/download/geodatosbolivia_sergeomin_idesig_aerofotogrametria_indice_fotos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8850653
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/sergeomin_idesig.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/aerofotogrametria_indice_fotos/collection.json"
      format: "application/json"
      publisher:
        name: "Catálogo IDESIG de Sergeomin"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/aerofotogrametria_indice_fotos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Catálogo IDESIG de Sergeomin"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/aerofotogrametria_indice_fotos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.576671, -23.028399, -57.238836, -10.821155]
---

# INDICE_FOTOS

Capa vectorial aerofotogrametria:INDICE_FOTOS de Catálogo IDESIG de Sergeomin archivada en Archive.org.

## Ficha técnica

- **Capa original:** `aerofotogrametria:INDICE_FOTOS`[^metadata]
- **Fuente:** [Catálogo IDESIG de Sergeomin](../services/sergeomin_idesig.md)
- **Ítem Archive.org:** [`geodatosbolivia_sergeomin_idesig_aerofotogrametria_indice_fotos`](https://archive.org/details/geodatosbolivia_sergeomin_idesig_aerofotogrametria_indice_fotos)[^archive]
- **Fecha de archivado:** `2026-11-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 29145
- **Extensión WGS84:** `[-69.576671, -23.028399, -57.238836, -10.821155]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/aerofotogrametria_indice_fotos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_sergeomin_idesig_aerofotogrametria_indice_fotos) (`https://archive.org/details/geodatosbolivia_sergeomin_idesig_aerofotogrametria_indice_fotos`).
[^metadata]: Metadatos de aerofotogrametria:INDICE_FOTOS en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/aerofotogrametria_indice_fotos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/aerofotogrametria_indice_fotos/datapackage.json`).
