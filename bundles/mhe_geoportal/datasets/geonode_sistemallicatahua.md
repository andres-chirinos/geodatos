---
type: "Dataset"
title: "SistemaLLicaTahua"
description: "Capa vectorial geonode:SistemaLLicaTahua de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mhe_geoportal"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_sistemallicatahua"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_sistemallicatahua)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sistemallicatahua/metadata.json"
    title: "Metadatos de geonode:SistemaLLicaTahua en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sistemallicatahua/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "SistemaLLicaTahua"
    alt_label:
      - "geonode:SistemaLLicaTahua"
      - "geodatosbolivia_mhe_geoportal_geonode_sistemallicatahua"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_sistemallicatahua/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 32576
      sha256: "a8c52060fa63b4f71104e51295a1f0345629e0ea4b647bf16ecff9e01f5d2f88"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_sistemallicatahua/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 91196
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_sistemallicatahua/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 35374
      sha256: "468f88cf60f93a0575e82af7b430fe34647099c7e140767f87352cc7ea677b84"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mhe_geoportal.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sistemallicatahua/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sistemallicatahua/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sistemallicatahua/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.63812, -20.11963, -67.58911, -19.54457]
---

# SistemaLLicaTahua

Capa vectorial geonode:SistemaLLicaTahua de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:SistemaLLicaTahua`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_sistemallicatahua`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_sistemallicatahua)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.63812, -20.11963, -67.58911, -19.54457]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sistemallicatahua/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_sistemallicatahua) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_sistemallicatahua`).
[^metadata]: Metadatos de geonode:SistemaLLicaTahua en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sistemallicatahua/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sistemallicatahua/datapackage.json`).
