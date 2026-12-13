---
type: "Dataset"
title: "estructura_vial"
description: "Capa vectorial DEGEM:estructura_vial de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_ssem"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_estructura_vial"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_degem_estructura_vial)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_estructura_vial/metadata.json"
    title: "Metadatos de DEGEM:estructura_vial en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_estructura_vial/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "estructura_vial"
    alt_label:
      - "DEGEM:estructura_vial"
      - "geodatosbolivia_lapaz_ssem_degem_estructura_vial"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_estructura_vial/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2362314
      sha256: "660e7ccd208662104f1d7cdacb96f187ea1c0b10a4941af0907297ade6c80cbb"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_estructura_vial/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 18922791
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_estructura_vial/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 984919
      sha256: "1bc58bff1b5c0832251ed8608a13e087dd04694659e6eee28bc877755f152923"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_ssem.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_estructura_vial/collection.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_estructura_vial/datapackage.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_estructura_vial/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.171094, -16.6152, -68.008089, -16.402924]
---

# estructura_vial

Capa vectorial DEGEM:estructura_vial de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `DEGEM:estructura_vial`[^metadata]
- **Fuente:** [Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz](../services/lapaz_ssem.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_ssem_degem_estructura_vial`](https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_estructura_vial)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 26003
- **Extensión WGS84:** `[-68.171094, -16.6152, -68.008089, -16.402924]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_estructura_vial/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_degem_estructura_vial) (`https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_estructura_vial`).
[^metadata]: Metadatos de DEGEM:estructura_vial en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_estructura_vial/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_estructura_vial/datapackage.json`).
