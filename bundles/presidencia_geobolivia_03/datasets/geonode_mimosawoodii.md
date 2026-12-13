---
type: "Dataset"
title: "mimosawoodii"
description: "Capa vectorial geonode:mimosawoodii de GeoBolivia en Presidencia archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mimosawoodii"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mimosawoodii)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mimosawoodii/metadata.json"
    title: "Metadatos de geonode:mimosawoodii en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mimosawoodii/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "mimosawoodii"
    alt_label:
      - "geonode:mimosawoodii"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mimosawoodii"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mimosawoodii/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 17251
      sha256: "46d340894a22311e51c8132acc8bd55fdfba18f9459327309cb2bc9fb114772f"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mimosawoodii/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 408234
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mimosawoodii/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 56574
      sha256: "4a36b7fc126922381b0c2b702a345fdaffeeee01bf5a79225d949da5d11dda34"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mimosawoodii/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mimosawoodii/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mimosawoodii/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.299994, -17.466664, -66.399994, -16.524998]
---

# mimosawoodii

Capa vectorial geonode:mimosawoodii de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:mimosawoodii`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mimosawoodii`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mimosawoodii)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 544
- **Extensión WGS84:** `[-67.299994, -17.466664, -66.399994, -16.524998]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mimosawoodii/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mimosawoodii) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mimosawoodii`).
[^metadata]: Metadatos de geonode:mimosawoodii en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mimosawoodii/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mimosawoodii/datapackage.json`).
