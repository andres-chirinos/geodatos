---
type: "Dataset"
title: "FAJA_VUELO"
description: "Capa vectorial aerofotogrametria:FAJA_VUELO de Catálogo IDESIG de Sergeomin archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "sergeomin_idesig"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_sergeomin_idesig_aerofotogrametria_faja_vuelo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_sergeomin_idesig_aerofotogrametria_faja_vuelo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/aerofotogrametria_faja_vuelo/metadata.json"
    title: "Metadatos de aerofotogrametria:FAJA_VUELO en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/aerofotogrametria_faja_vuelo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "FAJA_VUELO"
    alt_label:
      - "aerofotogrametria:FAJA_VUELO"
      - "geodatosbolivia_sergeomin_idesig_aerofotogrametria_faja_vuelo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_sergeomin_idesig_aerofotogrametria_faja_vuelo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 492051
      sha256: "fe68319509f43d398bb603a76dca33674344d427d75be5b8183fc2e60a05845f"
    - ref: "https://archive.org/download/geodatosbolivia_sergeomin_idesig_aerofotogrametria_faja_vuelo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1342653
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/aerofotogrametria_faja_vuelo/collection.json"
      format: "application/json"
      publisher:
        name: "Catálogo IDESIG de Sergeomin"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/aerofotogrametria_faja_vuelo/datapackage.json"
      format: "application/json"
      publisher:
        name: "Catálogo IDESIG de Sergeomin"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/aerofotogrametria_faja_vuelo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.626872, -23.028399, -57.238838, -10.821155]
---

# FAJA_VUELO

Capa vectorial aerofotogrametria:FAJA_VUELO de Catálogo IDESIG de Sergeomin archivada en Archive.org.

## Ficha técnica

- **Capa original:** `aerofotogrametria:FAJA_VUELO`[^metadata]
- **Fuente:** [Catálogo IDESIG de Sergeomin](../services/sergeomin_idesig.md)
- **Ítem Archive.org:** [`geodatosbolivia_sergeomin_idesig_aerofotogrametria_faja_vuelo`](https://archive.org/details/geodatosbolivia_sergeomin_idesig_aerofotogrametria_faja_vuelo)[^archive]
- **Fecha de archivado:** `2026-11-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1168
- **Extensión WGS84:** `[-69.626872, -23.028399, -57.238838, -10.821155]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/aerofotogrametria_faja_vuelo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_sergeomin_idesig_aerofotogrametria_faja_vuelo) (`https://archive.org/details/geodatosbolivia_sergeomin_idesig_aerofotogrametria_faja_vuelo`).
[^metadata]: Metadatos de aerofotogrametria:FAJA_VUELO en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/aerofotogrametria_faja_vuelo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/aerofotogrametria_faja_vuelo/datapackage.json`).
