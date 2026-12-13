---
type: "Dataset"
title: "Catastro Lotes Certificados"
description: "Capa vectorial catastro:lotesCertificados de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_lotescertificados"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_catastro_lotescertificados)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_lotescertificados/metadata.json"
    title: "Metadatos de catastro:lotesCertificados en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_lotescertificados/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Catastro Lotes Certificados"
    alt_label:
      - "catastro:lotesCertificados"
      - "geodatosbolivia_lapaz_sit_alt_catastro_lotescertificados"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_lotescertificados/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 22251221
      sha256: "a2c48520cb3e026df2fa090b35c16736fd3cb915d3140778baddf76b5595f617"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_lotescertificados/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 101896190
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_lotescertificados/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 7130063
      sha256: "78e291e7af863b80e92ba49e558c27b9f7864453e92d50112a260aaf1d3ac2eb"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_lotescertificados/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_lotescertificados/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_lotescertificados/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170934, -16.608152, -67.726345, -15.861864]
---

# Catastro Lotes Certificados

Capa vectorial catastro:lotesCertificados de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `catastro:lotesCertificados`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_catastro_lotescertificados`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_lotescertificados)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 100000
- **Extensión WGS84:** `[-68.170934, -16.608152, -67.726345, -15.861864]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_lotescertificados/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_catastro_lotescertificados) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_lotescertificados`).
[^metadata]: Metadatos de catastro:lotesCertificados en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_lotescertificados/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_lotescertificados/datapackage.json`).
