---
type: "Dataset"
title: "justiciaarcuata"
description: "Capa vectorial geonode:justiciaarcuata de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_justiciaarcuata"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_justiciaarcuata)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciaarcuata/metadata.json"
    title: "Metadatos de geonode:justiciaarcuata en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciaarcuata/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "justiciaarcuata"
    alt_label:
      - "geonode:justiciaarcuata"
      - "geodatosbolivia_presidencia_geobolivia_geonode_justiciaarcuata"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_justiciaarcuata/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 29819
      sha256: "5d7ef396c7a3d652ecb9c38a31d74985c95c04c96c6b4e831f0c5acced7cac03"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_justiciaarcuata/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 747350
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_justiciaarcuata/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 49051
      sha256: "bcbfdfcc5284f1a14c5b391410f7980157c96f5572bdd66957b0933fc9142c71"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciaarcuata/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciaarcuata/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciaarcuata/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.466661, -18.124998, -62.866661, -14.966664]
---

# justiciaarcuata

Capa vectorial geonode:justiciaarcuata de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:justiciaarcuata`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_justiciaarcuata`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_justiciaarcuata)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 556
- **Extensión WGS84:** `[-67.466661, -18.124998, -62.866661, -14.966664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciaarcuata/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_justiciaarcuata) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_justiciaarcuata`).
[^metadata]: Metadatos de geonode:justiciaarcuata en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciaarcuata/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciaarcuata/datapackage.json`).
